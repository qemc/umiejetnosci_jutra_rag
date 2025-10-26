from __future__ import annotations
import sys
import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, Iterator, List, Sequence
from uuid import uuid4

from dotenv import load_dotenv
from qdrant_client import QdrantClient, models

from AI_utils.openai_integration import client as openai_client
from codex_output.qdrant_setup import (
    QdrantSettings,
    default_payload_schema,
    ensure_collection,
    get_qdrant_client,
)

load_dotenv()
SYS_PATH = Path(os.getenv('SYS_PATH'))
sys.path.append(SYS_PATH)

@dataclass
class ChunkRecord:
    chunk_index: int
    text: str
    metadata: Dict[str, object]
    segments: Sequence[Dict[str, object]]


def _load_json(path: Path) -> Dict[str, object]:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def _iter_chunk_records(chunk_file: Path) -> Iterator[ChunkRecord]:
    data = _load_json(chunk_file)
    metadata = dict(data.get("metadata", {}))
    chunks = data.get("chunks", [])
    for chunk in chunks:
        yield ChunkRecord(
            chunk_index=int(chunk.get("chunk_index", 0)),
            text=str(chunk.get("text", "")),
            metadata={
                **metadata,
                "source_path": str(chunk_file),
            },
            segments=chunk.get("segments", []),
        )


def _embed_texts(texts: Sequence[str], model: str) -> List[List[float]]:
    response = openai_client.embeddings.create(input=list(texts), model=model)
    return [list(item.embedding) for item in response.data]


def _batch(iterable: Sequence[ChunkRecord], size: int) -> Iterator[List[ChunkRecord]]:
    batch: List[ChunkRecord] = []
    for item in iterable:
        batch.append(item)
        if len(batch) >= size:
            yield batch
            batch = []
    if batch:
        yield batch


def _record_to_point(record: ChunkRecord, vector: List[float]) -> models.PointStruct:
    payload = {
        "week": record.metadata.get("week"),
        "lesson": record.metadata.get("lesson"),
        "video_name": record.metadata.get("video_name"),
        "chunk_index": record.chunk_index,
        "text": record.text,
        "segments": record.segments,
        "metadata": record.metadata,
    }
    return models.PointStruct(
        id=uuid4().hex,
        vector=vector,
        payload=payload,
    )


def _load_all_chunk_records(root: Path) -> List[ChunkRecord]:
    records: List[ChunkRecord] = []
    for json_path in sorted(root.rglob("*.json")):
        records.extend(list(_iter_chunk_records(json_path)))
    return records


def ingest_chunks(
    client: QdrantClient,
    settings: QdrantSettings,
    *,
    records: Sequence[ChunkRecord],
    embedding_model: str,
    batch_size: int = 64,
) -> int:
    inserted = 0
    for batch in _batch(records, batch_size):
        texts = [item.text for item in batch]
        vectors = _embed_texts(texts, embedding_model)
        if len(vectors) != len(batch):
            raise RuntimeError("Embedding service returned mismatched vector count.")
        points = [
            _record_to_point(record, vector)
            for record, vector in zip(batch, vectors)
        ]
        client.upsert(collection_name=settings.collection_name, points=points)
        inserted += len(points)
    return inserted


def run_ingestion_once() -> int:
    project_root = Path(__file__).resolve().parent.parent
    dotenv_path = project_root / ".env"
    if dotenv_path.exists():
        load_dotenv(dotenv_path=dotenv_path)

    chunks_root_raw = os.getenv("PATH_SEM")
    if not chunks_root_raw:
        raise RuntimeError("PATH_SEM environment variable must point to chunked data.")

    embedding_model = os.getenv("QDRANT_EMBEDDING_MODEL", "text-embedding-3-small")

    settings = QdrantSettings.from_env()
    client = get_qdrant_client(settings)

    ensure_collection(
        client,
        settings,
        payload_schema=default_payload_schema(),
    )

    records = _load_all_chunk_records(Path(chunks_root_raw))
    if not records:
        raise RuntimeError("No chunk records found to ingest.")

    inserted = ingest_chunks(
        client,
        settings,
        records=records,
        embedding_model=embedding_model,
    )
    return inserted


if __name__ == "__main__":
    total = run_ingestion_once()
    print(f"Ingestion complete. Inserted {total} chunks into Qdrant.")
