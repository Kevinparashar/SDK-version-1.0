# Line-by-line explanation: `udl/py/manager.py`

## What this file is

- This is a **Python source snapshot** used for documentation inside `sdk_module/`.
- The explanation is generated automatically using heuristics and is intended for onboarding.

## Coverage checklist

- Input handling: parameters, environment variables, external calls (where visible).
- Functionality: what each line contributes to the overall behavior.
- Output: return values and side effects (logging, DB writes, network calls).
- Methods/classes: identified via `class`/`def` lines.
- Libraries/tools: imports and their purpose (high-level).

_Generated: 2025-12-19T18:56:15_

## Line-by-line

| Line | Code | Explanation |
|---:|---|---|
| 1 | `"""` | Docstring start/marker: describes module/class/function intent and usage. |
| 2 | `UDL manager (minimal reference implementation).` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 3 | `` | Blank line used for readability / logical separation. |
| 4 | `This provides a working in-memory UDL store to remove "placeholder-only" gaps.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 5 | `It can be upgraded later to persistent PostgreSQL-backed storage.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 6 | `"""` | Docstring start/marker: describes module/class/function intent and usage. |
| 7 | `` | Blank line used for readability / logical separation. |
| 8 | `from __future__ import annotations` | Imports a library/module dependency needed by this file. |
| 9 | `` | Blank line used for readability / logical separation. |
| 10 | `import hashlib` | Imports a library/module dependency needed by this file. |
| 11 | `from dataclasses import replace` | Imports a library/module dependency needed by this file. |
| 12 | `from datetime import datetime, timezone` | Imports a library/module dependency needed by this file. |
| 13 | `from typing import Any, Dict, Iterable, List, Optional` | Imports a library/module dependency needed by this file. |
| 14 | `` | Blank line used for readability / logical separation. |
| 15 | `from itsm_sdk.udl.schema import UDLNode, UDLNodeType` | Imports a library/module dependency needed by this file. |
| 16 | `` | Blank line used for readability / logical separation. |
| 17 | `` | Blank line used for readability / logical separation. |
| 18 | `class UDLManager:` | Defines class \`UDLManager\`. This introduces a new type with attributes/methods. |
| 19 | `    """` | Docstring start/marker: describes module/class/function intent and usage. |
| 20 | `    Unified Data Layer manager (in-memory).` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 21 | `` | Blank line used for readability / logical separation. |
| 22 | `    Features (minimal):` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 23 | `    - store nodes` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 24 | `    - deduplicate by content hash` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 25 | `    - retrieve by id` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 26 | `    - soft delete` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 27 | `    - simple search (substring match)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 28 | `    """` | Docstring start/marker: describes module/class/function intent and usage. |
| 29 | `` | Blank line used for readability / logical separation. |
| 30 | `    def __init__(self) -> None:` | Defines function \`__init__(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 31 | `        self._by_id: Dict[str, UDLNode] = {}` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 32 | `        self._by_hash: Dict[str, str] = {}` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 33 | `` | Blank line used for readability / logical separation. |
| 34 | `    @staticmethod` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 35 | `    def _hash_content(content: str) -> str:` | Defines function \`_hash_content(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 36 | `        return hashlib.sha256(content.encode("utf-8")).hexdigest()` | Returns a value from the current function (output of the function). |
| 37 | `` | Blank line used for readability / logical separation. |
| 38 | `    def upsert(` | Defines function \`upsert(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 39 | `        self,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 40 | `        *,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 41 | `        node_type: UDLNodeType,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 42 | `        source: str,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 43 | `        source_id: str,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 44 | `        title: str,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 45 | `        content: str,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 46 | `        metadata: Optional[Dict[str, Any]] = None,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 47 | `    ) -> UDLNode:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 48 | `        if not content or not content.strip():` | Conditional branch: executes the block only when the condition is true. |
| 49 | `            raise ValueError("content must be non-empty")` | Raises an exception (signals an error/invalid state to the caller). |
| 50 | `        content_hash = self._hash_content(content)` | Assignment: stores a computed value into a named variable for later use. |
| 51 | `` | Blank line used for readability / logical separation. |
| 52 | `        existing_id = self._by_hash.get(content_hash)` | Assignment: stores a computed value into a named variable for later use. |
| 53 | `        now = datetime.now(timezone.utc)` | Assignment: stores a computed value into a named variable for later use. |
| 54 | `        if existing_id and existing_id in self._by_id:` | Conditional branch: executes the block only when the condition is true. |
| 55 | `            existing = self._by_id[existing_id]` | Assignment: stores a computed value into a named variable for later use. |
| 56 | `            # treat as new version update` | Comment: developer note; no runtime effect. |
| 57 | `            updated = replace(` | Assignment: stores a computed value into a named variable for later use. |
| 58 | `                existing,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 59 | `                updated_at=now,` | Assignment: stores a computed value into a named variable for later use. |
| 60 | `                version=existing.version + 1,` | Assignment: stores a computed value into a named variable for later use. |
| 61 | `                title=title or existing.title,` | Assignment: stores a computed value into a named variable for later use. |
| 62 | `                source=source or existing.source,` | Assignment: stores a computed value into a named variable for later use. |
| 63 | `                source_id=source_id or existing.source_id,` | Assignment: stores a computed value into a named variable for later use. |
| 64 | `                metadata=dict(existing.metadata) \| (metadata or {}),` | Assignment: stores a computed value into a named variable for later use. |
| 65 | `                deleted=False,` | Assignment: stores a computed value into a named variable for later use. |
| 66 | `                deleted_at=None,` | Assignment: stores a computed value into a named variable for later use. |
| 67 | `            )` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 68 | `            self._by_id[existing_id] = updated` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 69 | `            return updated` | Returns a value from the current function (output of the function). |
| 70 | `` | Blank line used for readability / logical separation. |
| 71 | `        node = UDLNode(` | Assignment: stores a computed value into a named variable for later use. |
| 72 | `            node_type=node_type,` | Assignment: stores a computed value into a named variable for later use. |
| 73 | `            source=source,` | Assignment: stores a computed value into a named variable for later use. |
| 74 | `            source_id=source_id,` | Assignment: stores a computed value into a named variable for later use. |
| 75 | `            title=title,` | Assignment: stores a computed value into a named variable for later use. |
| 76 | `            content=content,` | Assignment: stores a computed value into a named variable for later use. |
| 77 | `            metadata=dict(metadata or {}),` | Assignment: stores a computed value into a named variable for later use. |
| 78 | `            created_at=now,` | Assignment: stores a computed value into a named variable for later use. |
| 79 | `            updated_at=now,` | Assignment: stores a computed value into a named variable for later use. |
| 80 | `            version=1,` | Assignment: stores a computed value into a named variable for later use. |
| 81 | `        )` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 82 | `        self._by_id[node.node_id] = node` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 83 | `        self._by_hash[content_hash] = node.node_id` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 84 | `        return node` | Returns a value from the current function (output of the function). |
| 85 | `` | Blank line used for readability / logical separation. |
| 86 | `    def get(self, node_id: str, *, include_deleted: bool = False) -> Optional[UDLNode]:` | Defines function \`get(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 87 | `        node = self._by_id.get(node_id)` | Assignment: stores a computed value into a named variable for later use. |
| 88 | `        if node is None:` | Conditional branch: executes the block only when the condition is true. |
| 89 | `            return None` | Returns a value from the current function (output of the function). |
| 90 | `        if node.deleted and not include_deleted:` | Conditional branch: executes the block only when the condition is true. |
| 91 | `            return None` | Returns a value from the current function (output of the function). |
| 92 | `        return node` | Returns a value from the current function (output of the function). |
| 93 | `` | Blank line used for readability / logical separation. |
| 94 | `    def soft_delete(self, node_id: str) -> bool:` | Defines function \`soft_delete(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 95 | `        node = self._by_id.get(node_id)` | Assignment: stores a computed value into a named variable for later use. |
| 96 | `        if node is None or node.deleted:` | Conditional branch: executes the block only when the condition is true. |
| 97 | `            return False` | Returns a value from the current function (output of the function). |
| 98 | `        now = datetime.now(timezone.utc)` | Assignment: stores a computed value into a named variable for later use. |
| 99 | `        self._by_id[node_id] = replace(node, deleted=True, deleted_at=now, updated_at=now)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 100 | `        return True` | Returns a value from the current function (output of the function). |
| 101 | `` | Blank line used for readability / logical separation. |
| 102 | `    def search(self, query: str, *, limit: int = 50) -> List[UDLNode]:` | Defines function \`search(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 103 | `        if not query:` | Conditional branch: executes the block only when the condition is true. |
| 104 | `            return []` | Returns a value from the current function (output of the function). |
| 105 | `        q = query.lower()` | Assignment: stores a computed value into a named variable for later use. |
| 106 | `        out: List[UDLNode] = []` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 107 | `        for node in self._by_id.values():` | Loop: iterates over an iterable collection, executing the block for each item. |
| 108 | `            if node.deleted:` | Conditional branch: executes the block only when the condition is true. |
| 109 | `                continue` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 110 | `            if q in (node.title or "").lower() or q in (node.content or "").lower():` | Conditional branch: executes the block only when the condition is true. |
| 111 | `                out.append(node)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 112 | `                if len(out) >= limit:` | Conditional branch: executes the block only when the condition is true. |
| 113 | `                    break` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 114 | `        return out` | Returns a value from the current function (output of the function). |
| 115 | `` | Blank line used for readability / logical separation. |
| 116 | `` | Blank line used for readability / logical separation. |
