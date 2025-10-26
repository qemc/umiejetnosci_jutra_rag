from __future__ import annotations
import sys
import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence
from dotenv import load_dotenv
from qdrant_client import models
from AI_utils.openai_integration import ask_text, client as openai_client
from codex_output.qdrant_setup import QdrantSettings, get_qdrant_client

SYS_PATH = Path(os.getenv('SYS_PATH'))
sys.path.append(SYS_PATH)

@dataclass
class QueryPlan:
    query_type: str
    search_text: str
    filters: Dict[str, object]
    limit: int = 5


@dataclass
class RetrievedChunk:
    text: str
    score: Optional[float]
    payload: Dict[str, object]


class QueryEngine:
    def __init__(
        self,
        *,
        settings: QdrantSettings,
        embedding_model: str,
        llm_model: str = "gpt-5-mini",
    ) -> None:
        self.settings = settings
        self.embedding_model = embedding_model
        self.llm_model = llm_model
        self.client = get_qdrant_client(settings)

    def plan(self, user_query: str) -> QueryPlan:
        system_prompt = (
            "You are a planning assistant that prepares Qdrant vector database searches.\n"
            "Return a JSON object with keys: query_type ('semantic', 'metadata', or 'hybrid'), "
            "'search_text' (string), 'filters' (object whose keys map to payload fields such as "
            "week, lesson, or video_name), and 'limit' (integer between 1 and 10). "
            "For metadata queries, use an empty string for search_text. "
            "Only emit JSON. No explanations."
        )
        response = ask_text(
            user_prompt=user_query,
            system_prompt=system_prompt,
            model=self.llm_model,
        )
        plan = self._parse_plan(response, user_query)
        return plan

    def search(self, user_query: str) -> List[RetrievedChunk]:
        plan = self.plan(user_query)
        results = self._execute_plan(plan, user_query)
        return results

    def answer(self, user_query: str) -> str:
        chunks = self.search(user_query)
        return self.compose_answer(user_query, chunks)

    def compose_answer(
        self,
        user_query: str,
        chunks: Sequence[RetrievedChunk],
    ) -> str:
        context = self._format_chunks_for_context(chunks)
        system_prompt = (
            "You are an assistant that answers questions using provided reference material. "
            "If the context does not contain enough information, explain what is missing."
        )
        user_prompt = (
            f"Question:\n{user_query}\n\n"
            f"Reference material:\n{context}\n\n"
            "Write a concise answer that cites the relevant chunks by their index when possible."
        )
        return ask_text(
            user_prompt=user_prompt,
            system_prompt=system_prompt,
            model=self.llm_model,
        )

    def cli(self, *, limit: int = 5) -> None:
        print("Interactive Qdrant query CLI. Type 'exit' to quit.")
        while True:
            query = input("query> ").strip()
            if not query or query.lower() in {"exit", "quit"}:
                break
            plan = self.plan(query)
            plan.limit = limit
            chunks = self._execute_plan(plan, query)
            answer = self.compose_answer(query, chunks)
            print("---- Retrieved Chunks ----")
            for idx, chunk in enumerate(chunks, start=1):
                payload = chunk.payload
                score_display = f"{chunk.score:.3f}" if chunk.score is not None else "n/a"
                print(
                    f"[{idx}] score={score_display} week={payload.get('week')} "
                    f"lesson={payload.get('lesson')} video={payload.get('video_name')} "
                    f"chunk={payload.get('chunk_index')}"
                )
                print(f"     {chunk.text[:250]}...\n")
            print("---- Answer ----")
            print(answer)
            print()

    def _execute_plan(
        self,
        plan: QueryPlan,
        user_query: str,
    ) -> List[RetrievedChunk]:
        filter_ = self._build_filter(plan.filters)
        limit = plan.limit

        if plan.query_type == "metadata" and not plan.search_text:
            records, _ = self.client.scroll(
                collection_name=self.settings.collection_name,
                scroll_filter=filter_,
                limit=limit,
            )
            return [
                RetrievedChunk(
                    text=str(record.payload.get("text", "")),
                    score=None,
                    payload=record.payload or {},
                )
                for record in records
            ]

        query_text = plan.search_text or user_query
        vector = self._embed_text(query_text)
        response = self.client.search(
            collection_name=self.settings.collection_name,
            query_vector=vector,
            query_filter=filter_,
            limit=limit,
        )
        chunks = [
            RetrievedChunk(
                text=str(point.payload.get("text", "")),
                score=point.score,
                payload=point.payload or {},
            )
            for point in response
        ]

        if plan.query_type == "hybrid" and filter_:
            extra_needed = max(0, limit - len(chunks))
            if extra_needed:
                extra_records, _ = self.client.scroll(
                    collection_name=self.settings.collection_name,
                    scroll_filter=filter_,
                    limit=extra_needed,
                )
                for record in extra_records:
                    chunks.append(
                        RetrievedChunk(
                            text=str(record.payload.get("text", "")),
                            score=None,
                            payload=record.payload or {},
                        )
                    )
        return chunks

    def _embed_text(self, text: str) -> List[float]:
        response = openai_client.embeddings.create(
            input=[text],
            model=self.embedding_model,
        )
        return list(response.data[0].embedding)

    @staticmethod
    def _build_filter(filters: Dict[str, object]) -> Optional[models.Filter]:
        if not filters:
            return None

        conditions: List[models.FieldCondition] = []
        for key, value in filters.items():
            if value is None or value == "":
                continue
            if isinstance(value, (list, tuple, set)):
                conditions.append(
                    models.FieldCondition(
                        key=key,
                        match=models.MatchAny(any=list(value)),
                    )
                )
            else:
                conditions.append(
                    models.FieldCondition(
                        key=key,
                        match=models.MatchValue(value=value),
                    )
                )

        if not conditions:
            return None
        return models.Filter(must=conditions)

    @staticmethod
    def _format_chunks_for_context(chunks: Sequence[RetrievedChunk]) -> str:
        lines: List[str] = []
        for idx, chunk in enumerate(chunks, start=1):
            payload = chunk.payload
            header = (
                f"Chunk {idx} (week={payload.get('week')}, lesson={payload.get('lesson')}, "
                f"video={payload.get('video_name')}, chunk_index={payload.get('chunk_index')})"
            )
            lines.append(header)
            lines.append(chunk.text.strip())
            lines.append("")
        return "\n".join(lines).strip()

    @staticmethod
    def _parse_plan(raw_response: str, fallback_query: str) -> QueryPlan:
        try:
            payload = json.loads(raw_response)
        except json.JSONDecodeError:
            payload = {}

        query_type = str(payload.get("query_type", "semantic")).lower()
        if query_type not in {"semantic", "metadata", "hybrid"}:
            query_type = "semantic"

        search_text = str(payload.get("search_text", "")).strip()
        filters = payload.get("filters") or {}
        if not isinstance(filters, dict):
            filters = {}

        limit_raw = payload.get("limit")
        try:
            limit = int(limit_raw)
        except (TypeError, ValueError):
            limit = 5
        limit = max(1, min(limit, 10))

        if query_type == "semantic" and not search_text:
            search_text = fallback_query

        return QueryPlan(
            query_type=query_type,
            search_text=search_text,
            filters=filters,
            limit=limit,
        )


def build_engine_from_env(llm_model: str = "gpt-5-mini") -> QueryEngine:
    project_root = Path(__file__).resolve().parent.parent
    dotenv_path = project_root / ".env"
    if dotenv_path.exists():
        load_dotenv(dotenv_path=dotenv_path)

    embedding_model = os.getenv("QDRANT_EMBEDDING_MODEL", "text-embedding-3-small")
    settings = QdrantSettings.from_env()
    return QueryEngine(
        settings=settings,
        embedding_model=embedding_model,
        llm_model=llm_model,
    )


__all__ = [
    "QueryEngine",
    "QueryPlan",
    "RetrievedChunk",
    "build_engine_from_env",
]
