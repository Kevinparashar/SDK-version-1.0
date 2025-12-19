"""
UDL manager (minimal reference implementation).

This provides a working in-memory UDL store to remove "placeholder-only" gaps.
It can be upgraded later to persistent PostgreSQL-backed storage.
"""

from __future__ import annotations

import hashlib
from dataclasses import replace
from datetime import datetime, timezone
from typing import Any, Dict, Iterable, List, Optional

from itsm_sdk.udl.schema import UDLNode, UDLNodeType


class UDLManager:
    """
    Unified Data Layer manager (in-memory).

    Features (minimal):
    - store nodes
    - deduplicate by content hash
    - retrieve by id
    - soft delete
    - simple search (substring match)
    """

    def __init__(self) -> None:
        self._by_id: Dict[str, UDLNode] = {}
        self._by_hash: Dict[str, str] = {}

    @staticmethod
    def _hash_content(content: str) -> str:
        return hashlib.sha256(content.encode("utf-8")).hexdigest()

    def upsert(
        self,
        *,
        node_type: UDLNodeType,
        source: str,
        source_id: str,
        title: str,
        content: str,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> UDLNode:
        if not content or not content.strip():
            raise ValueError("content must be non-empty")
        content_hash = self._hash_content(content)

        existing_id = self._by_hash.get(content_hash)
        now = datetime.now(timezone.utc)
        if existing_id and existing_id in self._by_id:
            existing = self._by_id[existing_id]
            # treat as new version update
            updated = replace(
                existing,
                updated_at=now,
                version=existing.version + 1,
                title=title or existing.title,
                source=source or existing.source,
                source_id=source_id or existing.source_id,
                metadata=dict(existing.metadata) | (metadata or {}),
                deleted=False,
                deleted_at=None,
            )
            self._by_id[existing_id] = updated
            return updated

        node = UDLNode(
            node_type=node_type,
            source=source,
            source_id=source_id,
            title=title,
            content=content,
            metadata=dict(metadata or {}),
            created_at=now,
            updated_at=now,
            version=1,
        )
        self._by_id[node.node_id] = node
        self._by_hash[content_hash] = node.node_id
        return node

    def get(self, node_id: str, *, include_deleted: bool = False) -> Optional[UDLNode]:
        node = self._by_id.get(node_id)
        if node is None:
            return None
        if node.deleted and not include_deleted:
            return None
        return node

    def soft_delete(self, node_id: str) -> bool:
        node = self._by_id.get(node_id)
        if node is None or node.deleted:
            return False
        now = datetime.now(timezone.utc)
        self._by_id[node_id] = replace(node, deleted=True, deleted_at=now, updated_at=now)
        return True

    def search(self, query: str, *, limit: int = 50) -> List[UDLNode]:
        if not query:
            return []
        q = query.lower()
        out: List[UDLNode] = []
        for node in self._by_id.values():
            if node.deleted:
                continue
            if q in (node.title or "").lower() or q in (node.content or "").lower():
                out.append(node)
                if len(out) >= limit:
                    break
        return out


