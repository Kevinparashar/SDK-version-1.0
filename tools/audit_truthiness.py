"""
Repo Truthiness Audit

Goal: detect "hallucinated" / false information in docs by finding references to
paths (files/folders) that do not exist in the repository, plus a couple of
consistency checks (src snapshots vs sdk_module snapshots, packaging metadata).

This script writes NDJSON to:
  /home/kevin-parashar/Desktop/SDK Version 1.0/.cursor/debug.log

It is intentionally dependency-free (stdlib only).
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Iterable, Iterator, NamedTuple


REPO_ROOT = Path("/home/kevin-parashar/Desktop/SDK Version 1.0")
LOG_PATH = REPO_ROOT / ".cursor" / "debug.log"


class Finding(NamedTuple):
    file: str
    kind: str
    referenced: str
    reason: str


def _now_ms() -> int:
    return int(time.time() * 1000)


def _log(hypothesis_id: str, location: str, message: str, data: dict) -> None:
    payload = {
        "sessionId": "debug-session",
        "runId": os.environ.get("AUDIT_RUN_ID", "audit-1"),
        "hypothesisId": hypothesis_id,
        "location": location,
        "message": message,
        "data": data,
        "timestamp": _now_ms(),
    }
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with LOG_PATH.open("a", encoding="utf-8") as f:
        f.write(json.dumps(payload, ensure_ascii=False) + "\n")


def _iter_files(root: Path, exts: tuple[str, ...]) -> Iterator[Path]:
    for p in root.rglob("*"):
        # Ignore virtualenvs and installed third-party packages.
        # We only want to audit *this repo's* docs, not vendored/site-packages docs.
        parts = set(p.parts)
        if "venv" in parts or ".venv" in parts or "site-packages" in parts:
            continue
        if ".pytest_cache" in parts or "htmlcov" in parts:
            continue
        if p.is_file() and p.suffix.lower() in exts:
            yield p


_BACKTICK_RE = re.compile(r"`([^`\n\r]+)`")
_MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def _candidate_paths_from_text(text: str) -> Iterator[str]:
    # Backticks are the main way this repo references paths.
    for m in _BACKTICK_RE.finditer(text):
        yield m.group(1).strip()
    # Also include markdown links.
    for m in _MD_LINK_RE.finditer(text):
        yield m.group(1).strip()


def _looks_like_repo_path(s: str) -> bool:
    # Heuristics: avoid flagging random prose as a "path".
    if " " in s:
        return False
    if "=" in s:
        return False
    if s.startswith(("http://", "https://", "mailto:")):
        return False
    if s.startswith("#"):
        return False
    if s.startswith(("~", "$")):
        return False
    # Typical path-y signals
    return (
        "/" in s
        or s.endswith((".md", ".py", ".toml", ".ini", ".yml", ".yaml", ".json", ".sh", ".svg", ".png", ".pdf", ".txt"))
    )


def _normalize_ref(ref: str) -> str:
    # Strip leading ./ and root slashes for repo-relative checks.
    ref = ref.strip()
    if ref.startswith("./"):
        ref = ref[2:]
    if ref.startswith("/"):
        # If user references absolute path into this repo, convert to relative.
        try:
            p = Path(ref)
            ref = str(p.relative_to(REPO_ROOT))
        except Exception:
            # keep as-is; it'll fail existence check and be reported
            pass
    return ref


def _is_placeholder_ref(ref: str) -> bool:
    # Placeholders/templates/wildcards are not "real" file paths.
    return any(x in ref for x in ("<", ">", "*", "...", "{", "}", "\\"))


def _path_exists(repo_root: Path, base_dir: Path, ref: str) -> tuple[bool, str]:
    """
    Check whether `ref` exists as either:
      - repo-root relative
      - file-relative (base_dir relative to repo)
      - src-layout correction: if ref begins with itsm_sdk/, also try src/itsm_sdk/...

    Returns (exists, resolution_kind)
      - resolution_kind is one of: repo_root, file_relative, src_prefixed, missing
    """
    # 1) repo-root relative
    p1 = repo_root / ref
    if p1.exists():
        return True, "repo_root"

    # 2) file-relative
    try:
        rel_base = base_dir.relative_to(repo_root)
        p2 = repo_root / rel_base / ref
        if p2.exists():
            return True, "file_relative"
    except Exception:
        # base_dir may not be under repo_root; ignore
        pass

    # 3) src-layout correction
    if ref.startswith("itsm_sdk/"):
        p3 = repo_root / "src" / ref
        if p3.exists():
            return True, "src_prefixed"

    # 4) sdk_module-relative: docs inside sdk_module commonly reference paths like `ai/py/gateway.py`
    try:
        rel_base = base_dir.relative_to(repo_root)
        if rel_base.parts and rel_base.parts[0] == "sdk_module" and not ref.startswith("sdk_module/"):
            p4 = repo_root / "sdk_module" / ref
            if p4.exists():
                return True, "sdk_module_relative"
    except Exception:
        pass

    return False, "missing"


def audit_doc_path_references(repo_root: Path) -> list[Finding]:
    findings: list[Finding] = []
    doc_files = list(_iter_files(repo_root, (".md", ".txt")))
    _log("A", "tools/audit_truthiness.py", "scan_docs_start", {"doc_files": len(doc_files)})

    for fp in doc_files:
        try:
            text = fp.read_text(encoding="utf-8", errors="replace")
        except Exception as e:
            findings.append(Finding(str(fp.relative_to(repo_root)), "read_error", "", f"{type(e).__name__}: {e}"))
            continue

        for raw in _candidate_paths_from_text(text):
            if not _looks_like_repo_path(raw):
                continue
            ref = _normalize_ref(raw)
            # Ignore pure anchors or empty refs.
            if not ref or ref.startswith("#"):
                continue
            if _is_placeholder_ref(ref):
                continue
            # Avoid flagging things like ".py" or ".md" or "postgresql+asyncpg://"
            if ref in (".py", ".md") or ref.endswith("://"):
                continue
            # Logs are runtime artifacts; don't treat as "missing docs reference".
            if ref.endswith(".log"):
                continue
            # Strings like ".png/.jpg/.pdf" are file-type examples, not paths.
            if "/" in ref and all(part.startswith(".") for part in ref.split("/") if part):
                continue

            # If it looks like a repo-local path and doesn't exist, flag it.
            ok, how = _path_exists(repo_root, fp.parent, ref)
            if not ok:
                findings.append(
                    Finding(
                        str(fp.relative_to(repo_root)),
                        "missing_path_reference",
                        raw,
                        f"Referenced path not found (checked repo-root + file-relative; normalized `{ref}`)",
                    )
                )
            elif how == "src_prefixed":
                # Exists but docs are referencing pre-src-layout paths.
                findings.append(
                    Finding(
                        str(fp.relative_to(repo_root)),
                        "outdated_path_reference",
                        raw,
                        f"Path exists under src-layout (should likely be `src/{ref}`)",
                    )
                )

    _log(
        "A",
        "tools/audit_truthiness.py",
        "scan_docs_done",
        {"findings": len(findings)},
    )
    return findings


def _sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def audit_sdk_module_snapshots(repo_root: Path) -> list[Finding]:
    """
    Check that sdk_module/<module>/py snapshots match their source-of-truth files.
    """
    findings: list[Finding] = []
    src_root = repo_root / "src"
    sdk_module_root = repo_root / "sdk_module"
    _log("B", "tools/audit_truthiness.py", "scan_snapshots_start", {})

    if not src_root.exists() or not sdk_module_root.exists():
        _log("B", "tools/audit_truthiness.py", "scan_snapshots_skipped", {"reason": "missing src/ or sdk_module/"})
        return findings

    # Mapping: sdk_module/<module>/py/... -> src/... or tests/examples/alembic for those modules
    # For itsm_sdk modules, map to src/itsm_sdk/<module>/...
    module_map = {
        "foundation": repo_root / "src" / "itsm_sdk" / "foundation",
        "infra": repo_root / "src" / "itsm_sdk" / "infra",
        "domain": repo_root / "src" / "itsm_sdk" / "domain",
        "ai": repo_root / "src" / "itsm_sdk" / "ai",
        "etl": repo_root / "src" / "itsm_sdk" / "etl",
        "udl": repo_root / "src" / "itsm_sdk" / "udl",
        "tests": repo_root / "tests",
        "examples": repo_root / "examples",
        "alembic": repo_root / "alembic",
    }

    compared = 0
    mismatched = 0

    for module, src_base in module_map.items():
        snap_base = sdk_module_root / module / "py"
        if not snap_base.exists() or not src_base.exists():
            continue

        for snap_file in snap_base.rglob("*.py"):
            rel = snap_file.relative_to(snap_base)
            src_file = src_base / rel
            if not src_file.exists():
                findings.append(
                    Finding(
                        str(snap_file.relative_to(repo_root)),
                        "snapshot_source_missing",
                        str(src_file.relative_to(repo_root)) if src_file.is_absolute() else str(src_file),
                        "Snapshot exists but corresponding source file missing",
                    )
                )
                continue

            compared += 1
            if _sha256_file(snap_file) != _sha256_file(src_file):
                mismatched += 1
                findings.append(
                    Finding(
                        str(snap_file.relative_to(repo_root)),
                        "snapshot_mismatch",
                        str(src_file.relative_to(repo_root)),
                        "Snapshot content differs from source-of-truth",
                    )
                )

    _log(
        "B",
        "tools/audit_truthiness.py",
        "scan_snapshots_done",
        {"compared": compared, "mismatched": mismatched, "findings": len(findings)},
    )
    return findings


def audit_packaging_consistency(repo_root: Path) -> list[Finding]:
    findings: list[Finding] = []
    pyproject = repo_root / "pyproject.toml"
    requirements = repo_root / "requirements.txt"
    _log("C", "tools/audit_truthiness.py", "scan_packaging_start", {})

    if pyproject.exists():
        txt = pyproject.read_text(encoding="utf-8", errors="replace")
        # Minimal check: project dependencies missing from pyproject while requirements exists.
        has_deps = bool(re.search(r"^\s*dependencies\s*=\s*\[", txt, flags=re.MULTILINE))
        if requirements.exists() and not has_deps:
            findings.append(
                Finding(
                    "pyproject.toml",
                    "packaging_metadata_gap",
                    "dependencies",
                    "pyproject.toml has no [project].dependencies; requirements.txt is present (not a hallucination, but not 'single source of truth')",
                )
            )

    _log("C", "tools/audit_truthiness.py", "scan_packaging_done", {"findings": len(findings)})
    return findings


def main() -> int:
    _log("Z", "tools/audit_truthiness.py", "audit_start", {"repo_root": str(REPO_ROOT)})

    findings: list[Finding] = []
    findings.extend(audit_doc_path_references(REPO_ROOT))
    findings.extend(audit_sdk_module_snapshots(REPO_ROOT))
    findings.extend(audit_packaging_consistency(REPO_ROOT))

    # Emit findings (cap to avoid huge logs)
    cap = 200
    for i, f in enumerate(findings[:cap]):
        _log(
            "Z",
            "tools/audit_truthiness.py",
            "finding",
            {"idx": i, "file": f.file, "kind": f.kind, "referenced": f.referenced, "reason": f.reason},
        )
    _log("Z", "tools/audit_truthiness.py", "audit_done", {"total_findings": len(findings), "emitted": min(len(findings), cap)})

    # Non-zero exit if anything looks like false info.
    missing_refs = [f for f in findings if f.kind in ("missing_path_reference", "snapshot_mismatch", "snapshot_source_missing")]
    return 2 if missing_refs else 0


if __name__ == "__main__":
    raise SystemExit(main())


