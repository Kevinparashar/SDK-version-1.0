"""
ETL pipeline (minimal reference implementation).

This module turns raw inputs into normalized documents that can be stored in UDL.
It is intentionally simple and designed to be extended incrementally.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, Iterable, List, Optional


@dataclass(frozen=True)
class ETLDocument:
    """
    Canonical document produced by ETL.

    This is the contract ETL produces regardless of source system.
    """

    source: str
    source_id: str
    title: str
    content: str
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    metadata: Dict[str, Any] = field(default_factory=dict)


class ETLPipeline:
    """
    Minimal ETL pipeline.

    Responsibilities:
    - accept raw records (dict-like)
    - normalize into ETLDocument
    - optionally chunk/validate later (future extension)
    """

    def normalize_record(
        self,
        *,
        source: str,
        source_id: str,
        title: str,
        content: str,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> ETLDocument:
        if not source or not source_id:
            raise ValueError("source and source_id are required")
        if not title:
            title = source_id
        if content is None or not str(content).strip():
            raise ValueError("content must be non-empty")

        meta = metadata or {}
        now = datetime.now(timezone.utc)
        return ETLDocument(
            source=source,
            source_id=source_id,
            title=str(title),
            content=str(content),
            created_at=now,
            updated_at=now,
            metadata=dict(meta),
        )

    def normalize_many(self, records: Iterable[Dict[str, Any]]) -> List[ETLDocument]:
        docs: List[ETLDocument] = []
        for r in records:
            docs.append(
                self.normalize_record(
                    source=str(r.get("source", "")),
                    source_id=str(r.get("source_id", "")),
                    title=str(r.get("title", "")),
                    content=str(r.get("content", "")),
                    metadata=r.get("metadata") if isinstance(r.get("metadata"), dict) else None,
                )
            )
        return docs


