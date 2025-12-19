"""
UDL schema (minimal reference implementation).

UDLNode is the canonical unit stored in the Unified Data Layer.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Dict, Optional
from uuid import uuid4


class UDLNodeType(str, Enum):
    document = "document"
    message = "message"
    ticket = "ticket"
    image = "image"


@dataclass(frozen=True)
class UDLNode:
    """
    Minimal UDL node contract.

    Production systems may add:
    - multi-tenant boundaries
    - schema versioning
    - dedup/version history
    - content chunking and embeddings
    """

    node_id: str = field(default_factory=lambda: str(uuid4()))
    node_type: UDLNodeType = UDLNodeType.document
    source: str = ""
    source_id: str = ""
    title: str = ""
    content: str = ""
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    metadata: Dict[str, Any] = field(default_factory=dict)
    version: int = 1
    deleted: bool = False
    deleted_at: Optional[datetime] = None


