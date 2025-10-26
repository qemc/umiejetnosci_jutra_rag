from __future__ import annotations
import sys
from AI_utils.openAI_integration import client
from openai import OpenAI
from dataclasses import dataclass
from typing import List, Sequence, Dict, Any
import numpy as np
import sys
from collections import Counter, defaultdict
import json
from pathlib import Path
import os
from dotenv import load_dotenv

dotenv_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=dotenv_path)

PATH_PDF = Path(os.getenv('PATH_PDF'))
PATH_SEM = Path(os.getenv('PATH_SEM'))
SYS_PATH = Path(os.getenv('SYS_PATH'))
sys.path.append(SYS_PATH)




@dataclass
class Segment:

    start: float
    end: float
    text: str

@dataclass
class TimeChunk:

    start: float
    end: float
    text: str
    segments: List[Segment]


class UnionFind:

    def __init__(self, size: int) -> None:
        self.parent = list(range(size))

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> None:
        root_a = self.find(a)
        root_b = self.find(b)
        if root_a != root_b:
            self.parent[root_b] = root_a

def _create_chunk_from_segments(segments: Sequence[Segment]) -> TimeChunk:

    if not segments:
        raise ValueError("Cannot create a chunk from zero segments.")
        
    text_parts = [segment.text for segment in segments if segment.text]
    chunk_text = " ".join(text_parts).strip()
    
    return TimeChunk(
        start=segments[0].start,
        end=segments[-1].end,
        text=chunk_text,
        segments=list(segments),
    )

def _build_time_chunks(
    segments: Sequence[Segment], max_duration: int, max_gap: int
) -> List[TimeChunk]:
    chunks: List[TimeChunk] = []
    buffer: List[Segment] = [] 

    for segment in segments:
        if not segment.text.strip():
            continue
            
        if not buffer:
            buffer.append(segment)
            continue

        
        last_segment_end = buffer[-1].end
        exceeds_gap = (segment.start - last_segment_end) > max_gap

        current_chunk_start = buffer[0].start
        exceeds_duration = (segment.end - current_chunk_start) > max_duration

        if exceeds_duration or exceeds_gap:
            chunks.append(_create_chunk_from_segments(buffer))
            buffer = [segment] 
        else:
            buffer.append(segment)

    if buffer:
        chunks.append(_create_chunk_from_segments(buffer))

    return chunks

def _get_embeddings(
    chunks: List[TimeChunk], client: OpenAI, model: str
) -> List[np.ndarray]:
    
    texts = [chunk.text for chunk in chunks]
    if not texts:
        return []

    texts = [text.replace("\n", " ") for text in texts]
    
    try:
        response = client.embeddings.create(input=texts, model=model)
        
        embedding_list = [item.embedding for item in response.data]
        
        return [np.array(v) for v in embedding_list]
        
    except Exception as e:
        print(f"Error calling OpenAI API: {e}", file=sys.stderr)
        return [np.array([]) for _ in chunks]

def _calculate_cosine_similarity(vec_a: np.ndarray, vec_b: np.ndarray) -> float:
    if vec_a.size == 0 or vec_b.size == 0:
        return 0.0

    norm_a = np.linalg.norm(vec_a)
    norm_b = np.linalg.norm(vec_b)

    if norm_a == 0 or norm_b == 0:
        return 0.0

    # Calculate the dot product
    dot_product = np.dot(vec_a, vec_b)

    # The core cosine similarity formula
    return dot_product / (norm_a * norm_b)

def _determine_merge_groups(
    vectors: Sequence[np.ndarray], 
    similarity_threshold: float, 
    window: int
) -> List[List[int]]:
    length = len(vectors)
    if length == 0:
        return []

    union_find = UnionFind(length)

    for idx in range(length):
        vec_i = vectors[idx]

        for offset in range(1, window + 1):
            neighbor_idx = idx + offset
            
            if neighbor_idx >= length:
                break
                
            vec_j = vectors[neighbor_idx]

            similarity = _calculate_cosine_similarity(vec_i, vec_j)

            if similarity >= similarity_threshold:
                for bridge_idx in range(idx, neighbor_idx):
                    union_find.union(bridge_idx, bridge_idx + 1)
    
    groups: Dict[int, List[int]] = defaultdict(list)
    for idx in range(length):
        leader = union_find.find(idx)
        groups[leader].append(idx)

    # 7. Convert from a dictionary to a sorted list
    sorted_groups = [sorted(indices) for indices in groups.values()]
    sorted_groups.sort(key=lambda item: item[0]) # Sort groups by their start index
    return sorted_groups

def _merge_chunk_indices(
    chunks: Sequence[TimeChunk], 
    grouped_indices: Sequence[Sequence[int]]
) -> List[TimeChunk]:
    """Phase 4: Merges the base chunks according to the grouped indices."""
    
    final_chunks: List[TimeChunk] = []
    
    # 1. Loop through each group of indices
    # e.g., group = [2, 3, 4]
    for indices in grouped_indices:
        
        # 2. Get the actual chunk objects for this group
        selected_chunks = [chunks[idx] for idx in indices]
        
        # 3. Combine all segments from all chunks in the group
        all_segments: List[Segment] = []
        text_parts: List[str] = []
        for chunk in selected_chunks:
            all_segments.extend(chunk.segments)
            if chunk.text:
                text_parts.append(chunk.text)
                
        # 4. Create the new, single, merged chunk
        merged_chunk = TimeChunk(
            start=selected_chunks[0].start,
            end=selected_chunks[-1].end,
            text=" ".join(text_parts).strip(),
            segments=all_segments,
        )
        final_chunks.append(merged_chunk)
        
    return final_chunks

def seconds_to_time_str(total_seconds: float) -> str:
    """Converts a float number of seconds into an HH:MM:SS string."""
    total = max(0, int(round(total_seconds)))
    hours, remainder = divmod(total, 3600)
    minutes, seconds = divmod(remainder, 60)
    # Using HH:MM:SS format for videos that might be > 1 hour
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

def build_json_output(
    final_chunks: List[TimeChunk],
    metadata: dict,
    chunking_config: dict
) -> dict:
    
    
    chunks_payload = []
    for index, chunk in enumerate(final_chunks, start=1):
        
        segments_payload = []
        for segment in chunk.segments:
            segments_payload.append(
                {
                    "start_seconds": segment.start,
                    "end_seconds": segment.end,
                    "text": segment.text,
                }
            )
            
        
        chunks_payload.append(
            {
                "chunk_index": index,
                "start_seconds": chunk.start,
                "end_seconds": chunk.end,
                "start_time": seconds_to_time_str(chunk.start),
                "end_time": seconds_to_time_str(chunk.end),
                "text": chunk.text,
                "segments": segments_payload,
            }
        )

    output_data = {
        "metadata": metadata,
        "chunking_config": chunking_config,
        "chunks": chunks_payload,
    }
    
    return output_data

def save_json_output(output_data: Dict[str, Any], output_path: Path) -> None:

    print(output_data)

    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        

        with open(output_path ,"w", encoding="utf-8") as file:
            print("XD")
            json.dump(output_data, file, ensure_ascii=False, indent=2)
            
            
        print(f"Successfully saved output to: {output_path}")

    except IOError as e:
        print(f"Error: Failed to write JSON file to {output_path}", file=sys.stderr)
        print(f"Details: {e}", file=sys.stderr)
    except Exception as e:
        print(f"An unexpected error occurred during file saving: {e}", file=sys.stderr)
    
def create_semantic_chunks(
    segments: List[Segment],
    client: OpenAI = client,
    *,
    video_name: str,
    week: str,
    lesson: str,
    max_duration: int = 45,
    max_gap: int = 15,
    similarity_threshold: float = 0.90,
    merge_window: int = 3,
    embedding_model: str = "text-embedding-3-small",
    output_path: Path
) -> List[TimeChunk]:

    base_chunks = _build_time_chunks(
        segments, max_duration=max_duration, max_gap=max_gap
    )
    if not base_chunks:
        return []
    print(f"Phase 1 complete: Created {len(base_chunks)} base chunks.")

    embeddings = _get_embeddings(
        base_chunks, client=client, model=embedding_model
    )

    if not embeddings or len(embeddings) != len(base_chunks):
        print("Error: Failed to get embeddings. Returning time-based chunks.", file=sys.stderr)
        return base_chunks

    print(f"Phase 2 complete: Got {len(embeddings)} embedding vectors.")

    grouped_indices = _determine_merge_groups(
        embeddings, 
        similarity_threshold=similarity_threshold, 
        window=merge_window
    )
    print(f"Phase 3 complete: Found {len(grouped_indices)} final groups.")

    final_chunks = _merge_chunk_indices(base_chunks, grouped_indices)
    print(f"Phase 4 complete: Created {len(final_chunks)} final merged chunks.") 

    metadata = {
        "week": week,
        "lesson": lesson,
        "video_name": video_name,
        "chunks_number": len(final_chunks)
    }

    chunking_config = {
        'initiatl_segments_number': len(segments),
        'max_duration':max_duration,
        'max_gap':max_gap,
        'similarity_threshold':similarity_threshold,
        'merge_window':merge_window,
        'embedding_model':embedding_model,
    }

    

    save_json_output(build_json_output(final_chunks, metadata, chunking_config), output_path)

    return final_chunks, metadata, chunking_config
