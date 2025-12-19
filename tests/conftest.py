"""
Test bootstrap for src/ layout.

Industry-standard `src/` layout keeps packages under `src/`.
When running tests directly from the repo without `pip install -e .`,
we add `src/` to sys.path so `import itsm_sdk` works consistently.
"""

from __future__ import annotations

import sys
from pathlib import Path


_ROOT = Path(__file__).resolve().parents[1]
_SRC = _ROOT / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))


