from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Optional
import os
from dotenv import load_dotenv
from qdrant_client import QdrantClient, models
import sys

load_dotenv()
SYS_PATH = Path(os.getenv('SYS_PATH'))
sys.path.append(SYS_PATH)

@dataclass
class QdrantSettings:
    url: str
    collection_name: str
    api_key: Optional[str] = None
    grpc_port: Optional[int] = None
    prefer_grpc: bool = False
    vector_size: int = 1536
    distance: models.Distance = models.Distance.COSINE
    on_disk_payload: bool = False

    @classmethod
    def from_env(cls) -> "QdrantSettings":
        project_root = Path(__file__).resolve().parent.parent
        dotenv_path = project_root / ".env"
        if dotenv_path.exists():
            load_dotenv(dotenv_path=dotenv_path)

        url = os.getenv("QDRANT_URL")
        collection = os.getenv("QDRANT_COLLECTION")
        if not collection:
            raise RuntimeError("QDRANT_COLLECTION environment variable is required.")

        api_key = os.getenv("QDRANT_API_KEY") or None
        grpc_port_raw = os.getenv("QDRANT_GRPC_PORT")
        grpc_port = int(grpc_port_raw) if grpc_port_raw else None

        vector_size_raw = os.getenv("QDRANT_VECTOR_SIZE")
        vector_size = int(vector_size_raw) if vector_size_raw else 1536

        distance_name = os.getenv("QDRANT_DISTANCE", "COSINE").upper()
        distance = getattr(models.Distance, distance_name, models.Distance.COSINE)

        prefer_grpc = os.getenv("QDRANT_PREFER_GRPC", "false").lower() == "true"
        on_disk_payload = os.getenv("QDRANT_ON_DISK_PAYLOAD", "false").lower() == "true"

        return cls(
            url=url,
            api_key=api_key,
            collection_name=collection,
            grpc_port=grpc_port,
            prefer_grpc=prefer_grpc,
            vector_size=vector_size,
            distance=distance,
            on_disk_payload=on_disk_payload,
        )


def get_qdrant_client(settings: QdrantSettings) -> QdrantClient:
    return QdrantClient(
        url=settings.url,
        api_key=settings.api_key,
        grpc_port=settings.grpc_port,
        prefer_grpc=settings.prefer_grpc,
    )


def ensure_collection(
    client: QdrantClient,
    settings: QdrantSettings,
    *,
    payload_schema: Optional[Iterable[object]] = None,
) -> None:
    collections = client.get_collections().collections
    if any(collection.name == settings.collection_name for collection in collections):
        return

    vector_params = models.VectorParams(
        size=settings.vector_size,
        distance=settings.distance,
        on_disk=settings.on_disk_payload,
    )

    client.create_collection(
        collection_name=settings.collection_name,
        vectors_config=vector_params,
    )

    if payload_schema and hasattr(models, "FieldSchema"):
        client.set_payload_schema(
            collection_name=settings.collection_name,
            schema=list(payload_schema),
        )


def default_payload_schema() -> Iterable[object]:
    if not hasattr(models, "FieldSchema"):
        return []
    payload_schema_type = getattr(models, "PayloadSchemaType", None)
    if payload_schema_type is None:
        return []
    return [
        models.FieldSchema(
            name="week",
            data_type=payload_schema_type.KEYWORD,
        ),
        models.FieldSchema(
            name="lesson",
            data_type=payload_schema_type.KEYWORD,
        ),
        models.FieldSchema(
            name="video_name",
            data_type=payload_schema_type.KEYWORD,
        ),
        models.FieldSchema(
            name="chunk_index",
            data_type=payload_schema_type.INTEGER,
        ),
        models.FieldSchema(
            name="text",
            data_type=payload_schema_type.TEXT,
        ),
    ]


__all__ = [
    "QdrantSettings",
    "get_qdrant_client",
    "ensure_collection",
    "default_payload_schema",
]
