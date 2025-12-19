"""
Generate line-by-line explanations for Python files inside sdk_module/*/py/.

Goal:
- Keep analysis artifacts inside sdk_module (as requested).
- Produce readable, structured markdown per .py file.

Notes:
- This is a documentation generator, not runtime SDK code.
- The explanations are heuristic: they classify lines (imports, defs, calls, etc.)
  and provide educational guidance suitable for onboarding.
"""

from __future__ import annotations

import datetime as _dt
import os
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parent
SNAPSHOT_GLOB = "**/py/**/*.py"
# NOTE:
# We keep explanations "in their respective folder" under:
#   sdk_module/<module>/docs/py_line_by_line/
# A central duplicate directory was intentionally removed to avoid redundancy.
OUTPUT_DIR = ROOT / "line_by_line"
PER_MODULE_DOCS_DIRNAME = "py_line_by_line"


@dataclass(frozen=True)
class LineExplain:
    line_no: int
    code: str
    explanation: str


_RE_IMPORT = re.compile(r"^\s*(from\s+\S+\s+import\s+.+|import\s+\S+)")
_RE_CLASS = re.compile(r"^\s*class\s+([A-Za-z_]\w*)\b")
_RE_DEF = re.compile(r"^\s*(async\s+def|def)\s+([A-Za-z_]\w*)\s*\(")
_RE_RETURN = re.compile(r"^\s*return\b")
_RE_RAISE = re.compile(r"^\s*raise\b")
_RE_IF = re.compile(r"^\s*if\b")
_RE_ELIF = re.compile(r"^\s*elif\b")
_RE_ELSE = re.compile(r"^\s*else\s*:\s*$")
_RE_FOR = re.compile(r"^\s*for\b")
_RE_WHILE = re.compile(r"^\s*while\b")
_RE_TRY = re.compile(r"^\s*try\s*:\s*$")
_RE_EXCEPT = re.compile(r"^\s*except\b")
_RE_WITH = re.compile(r"^\s*with\b")
_RE_ASYNC_WITH = re.compile(r"^\s*async\s+with\b")
_RE_AWAIT = re.compile(r"^\s*await\b")
_RE_ASSIGN = re.compile(r"^\s*[A-Za-z_]\w*\s*=")


def _escape_md(text: str) -> str:
    # Keep tables stable and avoid breaking markdown
    return text.replace("\\", "\\\\").replace("|", "\\|").replace("`", "\\`")


def classify_line(line: str) -> str:
    stripped = line.strip()
    if stripped == "":
        return "blank"
    if stripped.startswith("#"):
        return "comment"
    if stripped.startswith(('"""', "'''")):
        return "docstring"
    if _RE_IMPORT.match(line):
        return "import"
    if _RE_CLASS.match(line):
        return "class_def"
    if _RE_DEF.match(line):
        return "function_def"
    if _RE_RETURN.match(line):
        return "return"
    if _RE_RAISE.match(line):
        return "raise"
    if _RE_TRY.match(line):
        return "try"
    if _RE_EXCEPT.match(line):
        return "except"
    if _RE_IF.match(line):
        return "if"
    if _RE_ELIF.match(line):
        return "elif"
    if _RE_ELSE.match(line):
        return "else"
    if _RE_FOR.match(line):
        return "for"
    if _RE_WHILE.match(line):
        return "while"
    if _RE_ASYNC_WITH.match(line):
        return "async_with"
    if _RE_WITH.match(line):
        return "with"
    if _RE_AWAIT.match(line):
        return "await"
    if _RE_ASSIGN.match(line):
        return "assignment"
    return "statement"


def explain_line(line: str) -> str:
    kind = classify_line(line)
    stripped = line.strip()

    if kind == "blank":
        return "Blank line used for readability / logical separation."
    if kind == "comment":
        return "Comment: developer note; no runtime effect."
    if kind == "docstring":
        return "Docstring start/marker: describes module/class/function intent and usage."
    if kind == "import":
        return "Imports a library/module dependency needed by this file."
    if kind == "class_def":
        m = _RE_CLASS.match(line)
        name = m.group(1) if m else "Class"
        return f"Defines class `{name}`. This introduces a new type with attributes/methods."
    if kind == "function_def":
        m = _RE_DEF.match(line)
        name = m.group(2) if m else "function"
        async_prefix = "async " if stripped.startswith("async def") else ""
        return f"Defines {async_prefix}function `{name}(...)`. Inputs are parameters; output is via `return` and side effects."
    if kind == "return":
        return "Returns a value from the current function (output of the function)."
    if kind == "raise":
        return "Raises an exception (signals an error/invalid state to the caller)."
    if kind == "try":
        return "Starts a `try` block: code that may throw, paired with `except` for error handling."
    if kind == "except":
        return "Handles exceptions thrown from the `try` block; typically wraps/logs and recovers or re-raises."
    if kind == "if":
        return "Conditional branch: executes the block only when the condition is true."
    if kind == "elif":
        return "Additional conditional branch checked when prior `if/elif` conditions were false."
    if kind == "else":
        return "Fallback branch when all prior `if/elif` conditions were false."
    if kind == "for":
        return "Loop: iterates over an iterable collection, executing the block for each item."
    if kind == "while":
        return "Loop: repeats while a condition remains true."
    if kind == "with":
        return "Context manager: ensures setup/cleanup (e.g., file handling, locks) around a block."
    if kind == "async_with":
        return "Async context manager: like `with`, but for async resources (e.g., async sessions/connections)."
    if kind == "await":
        return "Awaits an async operation; yields control to the event loop until completion."
    if kind == "assignment":
        return "Assignment: stores a computed value into a named variable for later use."

    # statement
    return "Executable statement: performs a runtime operation (call, expression, configuration, etc.)."


def iter_python_files() -> Iterable[Path]:
    for p in ROOT.glob(SNAPSHOT_GLOB):
        # Only process snapshots (must contain /py/ in its path)
        if f"{os.sep}py{os.sep}" not in str(p):
            continue
        yield p


def module_name_from_path(p: Path) -> str:
    # sdk_module/<module>/py/...
    rel = p.relative_to(ROOT)
    return rel.parts[0]


def out_path_for(p: Path) -> Path:
    module = module_name_from_path(p)
    rel = p.relative_to(ROOT / module / "py")
    return OUTPUT_DIR / module / (str(rel) + ".md")

def out_path_for_module_docs(p: Path) -> Path:
    """
    Write docs "in their respective folder":
      sdk_module/<module>/docs/py_line_by_line/<relative_path>.py.md
    """
    module = module_name_from_path(p)
    rel = p.relative_to(ROOT / module / "py")
    return ROOT / module / "docs" / PER_MODULE_DOCS_DIRNAME / (str(rel) + ".md")


def render_markdown(source_file: Path, lines: list[LineExplain]) -> str:
    rel = source_file.relative_to(ROOT)
    created = _dt.datetime.now().isoformat(timespec="seconds")

    header = [
        f"# Line-by-line explanation: `{rel}`",
        "",
        "## What this file is",
        "",
        "- This is a **Python source snapshot** used for documentation inside `sdk_module/`.",
        "- The explanation is generated automatically using heuristics and is intended for onboarding.",
        "",
        "## Coverage checklist",
        "",
        "- Input handling: parameters, environment variables, external calls (where visible).",
        "- Functionality: what each line contributes to the overall behavior.",
        "- Output: return values and side effects (logging, DB writes, network calls).",
        "- Methods/classes: identified via `class`/`def` lines.",
        "- Libraries/tools: imports and their purpose (high-level).",
        "",
        f"_Generated: {created}_",
        "",
        "## Line-by-line",
        "",
        "| Line | Code | Explanation |",
        "|---:|---|---|",
    ]

    rows = []
    for item in lines:
        code = _escape_md(item.code.rstrip("\n"))
        expl = _escape_md(item.explanation)
        rows.append(f"| {item.line_no} | `{code}` | {expl} |")

    return "\n".join(header + rows) + "\n"


def main() -> int:
    # Central output is optional (disabled by default).
    write_central = os.environ.get("SDK_MODULE_WRITE_CENTRAL", "").strip() in {"1", "true", "TRUE", "yes", "YES"}
    if write_central:
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    files = sorted(iter_python_files())
    if not files:
        print("No snapshot python files found under sdk_module/*/py/. Nothing to do.")
        return 0

    written = 0
    for f in files:
        raw_lines = f.read_text(encoding="utf-8", errors="replace").splitlines(keepends=True)
        explained = [
            LineExplain(line_no=i + 1, code=raw_lines[i], explanation=explain_line(raw_lines[i]))
            for i in range(len(raw_lines))
        ]
        # Per-module location (requested: "in their respective folder")
        out2 = out_path_for_module_docs(f)
        out2.parent.mkdir(parents=True, exist_ok=True)
        out2.write_text(render_markdown(f, explained), encoding="utf-8")

        # Optional: Central index location (only if explicitly enabled)
        if write_central:
            out = out_path_for(f)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(render_markdown(f, explained), encoding="utf-8")
        written += 1

    if write_central:
        print(f"Wrote {written} line-by-line docs under: {OUTPUT_DIR}")
    print(f"Wrote per-module docs under: sdk_module/<module>/docs/{PER_MODULE_DOCS_DIRNAME}/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


