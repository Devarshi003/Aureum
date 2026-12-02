"""Phase 0 smoke test — proves the package import path works."""

import sys
from pathlib import Path

# Allow `import goldlab` without an editable install yet.
ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import goldlab  # noqa: E402


def test_goldlab_imports():
    assert goldlab.__version__ == "0.0.0"
