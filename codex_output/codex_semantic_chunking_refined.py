from __future__ import annotations
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple
import json
import os
import re
from collections import defaultdict
import numpy as np
from openai import OpenAI
from dotenv import load_dotenv
from AI_utils.openai_integration import client as default_client


TIMESTAMP_PATTERN = re.compile(r"^\s*(\d{1,2}:\d{2}(?::\d{2})?)\s*(.*)$")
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
    segments: List[Segment] = field(default_factory=list)


@dataclass
class ChunkingConfig:
    max_duration: int = 45
    max_gap: int = 15
    similarity_threshold: float = 0.90
    merge_window: int = 3
    min_words_per_segment: int = 4
    default_segment_duration: int = 5
    embedding_model: str = "text-embedding-3-small"


def _time_str_to_seconds(timestamp: str) -> float:
    parts = timestamp.strip().split(":")
    if len(parts) == 2:
        hours = 0
        minutes, seconds = parts
    elif len(parts) == 3:
        hours, minutes, seconds = parts
    else:
        raise ValueError(f"Unexpected timestamp format: {timestamp}")
    return int(hours) * 3600 + int(minutes) * 60 + float(seconds.replace(",", "."))


def _assign_segment_ends(segments: List[Segment], default_duration: int) -> None:
    if not segments:
        return
    for idx in range(len(segments) - 1):
        segments[idx].end = max(segments[idx].start, segments[idx + 1].start)
    segments[-1].end = segments[-1].start + default_duration


def _count_words(text: str) -> int:
    return len(text.split())


def parse_segments_from_transcript(
    transcript_text: str,
    *,
    min_words: int,
    default_segment_duration: int,
) -> List[Segment]:
    segments: List[Segment] = []
    active_start: Optional[float] = None
    buffer: List[str] = []

    for line in transcript_text.splitlines():
        match = TIMESTAMP_PATTERN.match(line)
        if match:
            if active_start is not None and buffer:
                text = " ".join(buffer).strip()
                if _count_words(text) >= min_words:
                    segments.append(Segment(start=active_start, end=0.0, text=text))
            timestamp, remainder = match.groups()
            try:
                active_start = _time_str_to_seconds(timestamp)
            except ValueError:
                active_start = None
                buffer = []
                continue
            buffer = [remainder.strip()] if remainder.strip() else []
        else:
            stripped = line.strip()
            if active_start is not None and stripped:
                buffer.append(stripped)

    if active_start is not None and buffer:
        text = " ".join(buffer).strip()
        if _count_words(text) >= min_words:
            segments.append(Segment(start=active_start, end=0.0, text=text))

    _assign_segment_ends(segments, default_segment_duration)
    return segments


def load_segments_from_json(
    json_data: Dict[str, object],
    config: ChunkingConfig,
) -> List[Segment]:
    transcript_text = str(json_data.get("text", ""))
    return parse_segments_from_transcript(
        transcript_text,
        min_words=config.min_words_per_segment,
        default_segment_duration=config.default_segment_duration,
    )


def seconds_to_hhmmss(total_seconds: float) -> str:
    value = max(0, int(round(total_seconds)))
    hours, remainder = divmod(value, 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


class DisjointSet:
    def __init__(self, size: int) -> None:
        self.parent = list(range(size))

    def find(self, item: int) -> int:
        while self.parent[item] != item:
            self.parent[item] = self.parent[self.parent[item]]
            item = self.parent[item]
        return item

    def union(self, a: int, b: int) -> None:
        root_a = self.find(a)
        root_b = self.find(b)
        if root_a != root_b:
            self.parent[root_b] = root_a


class SemanticChunker:
    def __init__(
        self,
        *,
        client: Optional[OpenAI] = None,
        config: Optional[ChunkingConfig] = None,
    ) -> None:
        self.client = client or default_client
        self.config = config or ChunkingConfig()

    def chunk(self, segments: Sequence[Segment]) -> List[TimeChunk]:
        base_chunks = self._build_time_chunks(segments)
        if not base_chunks:
            return []

        embeddings = self._get_embeddings(base_chunks)
        if embeddings is None:
            return base_chunks

        grouped_indices = self._determine_merge_groups(embeddings)
        return self._merge_chunk_indices(base_chunks, grouped_indices)

    def _build_time_chunks(self, segments: Sequence[Segment]) -> List[TimeChunk]:
        chunks: List[TimeChunk] = []
        buffer: List[Segment] = []

        for segment in segments:
            if not segment.text.strip():
                continue
            if not buffer:
                buffer.append(segment)
                continue

            exceeds_gap = (segment.start - buffer[-1].end) > self.config.max_gap
            exceeds_duration = (
                segment.end - buffer[0].start
            ) > self.config.max_duration

            if exceeds_gap or exceeds_duration:
                chunks.append(self._create_chunk(buffer))
                buffer = [segment]
            else:
                buffer.append(segment)

        if buffer:
            chunks.append(self._create_chunk(buffer))
        return chunks

    @staticmethod
    def _create_chunk(segments: Sequence[Segment]) -> TimeChunk:
        text = " ".join(segment.text for segment in segments).strip()
        return TimeChunk(
            start=segments[0].start,
            end=segments[-1].end,
            text=text,
            segments=list(segments),
        )

    def _get_embeddings(self, chunks: Sequence[TimeChunk]) -> Optional[List[np.ndarray]]:
        texts = [chunk.text.replace("\n", " ") for chunk in chunks if chunk.text]
        if len(texts) != len(chunks):
            return None
        try:
            response = self.client.embeddings.create(
                input=texts,
                model=self.config.embedding_model,
            )
        except Exception:
            return None
        vectors = [item.embedding for item in response.data]
        if len(vectors) != len(chunks):
            return None
        return [np.array(vector) for vector in vectors]

    def _determine_merge_groups(
        self,
        vectors: Sequence[np.ndarray],
    ) -> List[List[int]]:
        total = len(vectors)
        if total == 0:
            return []

        disjoint_set = DisjointSet(total)
        for idx in range(total):
            vec_i = vectors[idx]
            for offset in range(1, self.config.merge_window + 1):
                neighbor = idx + offset
                if neighbor >= total:
                    break

                vec_j = vectors[neighbor]
                similarity = self._cosine_similarity(vec_i, vec_j)
                if similarity >= self.config.similarity_threshold:
                    for link in range(idx, neighbor):
                        disjoint_set.union(link, link + 1)

        grouped: Dict[int, List[int]] = defaultdict(list)
        for idx in range(total):
            grouped[disjoint_set.find(idx)].append(idx)

        result = [sorted(indices) for indices in grouped.values()]
        result.sort(key=lambda group: group[0])
        return result

    @staticmethod
    def _cosine_similarity(vec_a: np.ndarray, vec_b: np.ndarray) -> float:
        if vec_a.size == 0 or vec_b.size == 0:
            return 0.0
        norm_a = np.linalg.norm(vec_a)
        norm_b = np.linalg.norm(vec_b)
        if norm_a == 0 or norm_b == 0:
            return 0.0
        return float(np.dot(vec_a, vec_b) / (norm_a * norm_b))

    def _merge_chunk_indices(
        self,
        chunks: Sequence[TimeChunk],
        grouped_indices: Sequence[Sequence[int]],
    ) -> List[TimeChunk]:
        merged: List[TimeChunk] = []
        for group in grouped_indices:
            selected = [chunks[index] for index in group]
            segments: List[Segment] = []
            texts: List[str] = []
            for chunk in selected:
                segments.extend(chunk.segments)
                if chunk.text:
                    texts.append(chunk.text)
            merged.append(
                TimeChunk(
                    start=selected[0].start,
                    end=selected[-1].end,
                    text=" ".join(texts).strip(),
                    segments=segments,
                )
            )
        return merged


def build_json_payload(
    chunks: Sequence[TimeChunk],
    *,
    metadata: Dict[str, object],
    config: ChunkingConfig,
) -> Dict[str, object]:
    chunks_payload: List[Dict[str, object]] = []
    for index, chunk in enumerate(chunks, start=1):
        segments_payload = [
            {
                "start_seconds": segment.start,
                "end_seconds": segment.end,
                "text": segment.text,
            }
            for segment in chunk.segments
        ]
        chunks_payload.append(
            {
                "chunk_index": index,
                "start_seconds": chunk.start,
                "end_seconds": chunk.end,
                "start_time": seconds_to_hhmmss(chunk.start),
                "end_time": seconds_to_hhmmss(chunk.end),
                "text": chunk.text,
                "keywords": [],
                "segments": segments_payload,
            }
        )

    return {
        "metadata": metadata,
        "chunking_config": {
            "initial_segments": metadata.get("segments_source_count"),
            "max_duration": config.max_duration,
            "max_gap": config.max_gap,
            "similarity_threshold": config.similarity_threshold,
            "merge_window": config.merge_window,
            "embedding_model": config.embedding_model,
            "min_words_per_segment": config.min_words_per_segment,
        },
        "chunks": chunks_payload,
    }


def write_json_payload(data: Dict[str, object], destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)


def _load_json_file(path: Path) -> Optional[Dict[str, object]]:
    try:
        with path.open("r", encoding="utf-8") as handle:
            return json.load(handle)
    except (OSError, json.JSONDecodeError):
        return None


def _resolve_env_path(variable_name: str) -> Optional[Path]:
    value = os.getenv(variable_name)
    return Path(value) if value else None


class SemanticChunkingRunner:
    def __init__(
        self,
        *,
        input_root: Path,
        output_root: Path,
        chunker: Optional[SemanticChunker] = None,
    ) -> None:
        self.input_root = input_root
        self.output_root = output_root
        self.chunker = chunker or SemanticChunker()

    def run(self) -> List[Tuple[Path, Path]]:
        processed: List[Tuple[Path, Path]] = []
        for source_file in sorted(self.input_root.rglob("*.json")):
            json_data = _load_json_file(source_file)
            if not json_data:
                continue

            week = str(json_data.get("week", ""))
            lesson = str(json_data.get("lesson", ""))
            video_name = str(json_data.get("video_name", source_file.stem))
            segments = load_segments_from_json(json_data, self.chunker.config)
            if not segments:
                continue

            chunks = self.chunker.chunk(segments)
            metadata = {
                "week": week,
                "lesson": lesson,
                "video_name": video_name,
                "chunks_number": len(chunks),
                "segments_source_count": len(segments),
            }
            payload = build_json_payload(
                chunks,
                metadata=metadata,
                config=self.chunker.config,
            )

            destination = self.output_root / week / lesson / f"{video_name}.json"
            write_json_payload(payload, destination)
            processed.append((source_file, destination))
        return processed


def run_from_env(config: Optional[ChunkingConfig] = None) -> List[Tuple[Path, Path]]:
    root = Path(__file__).resolve().parent.parent
    dotenv_path = root / ".env"
    if dotenv_path.exists():
        load_dotenv(dotenv_path=dotenv_path)

    input_root = _resolve_env_path("PATH_JSON")
    output_root = _resolve_env_path("PATH_SEM")
    if input_root is None or output_root is None:
        raise RuntimeError("PATH_JSON and PATH_SEM must be set before running.")

    runner = SemanticChunkingRunner(
        input_root=input_root,
        output_root=output_root,
        chunker=SemanticChunker(config=config),
    )
    return runner.run()


__all__ = [
    "Segment",
    "TimeChunk",
    "ChunkingConfig",
    "SemanticChunker",
    "SemanticChunkingRunner",
    "parse_segments_from_transcript",
    "load_segments_from_json",
    "build_json_payload",
    "write_json_payload",
    "run_from_env",
]
