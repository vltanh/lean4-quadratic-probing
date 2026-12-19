"""Run each fixed-order diagnostic and compare its transcript exactly."""
from difflib import unified_diff
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
suites = sorted(
    path for path in (root / "docs/research").glob("*/check_*.py")
    if path.parent.name != "locality"
)
if not suites:
    raise SystemExit("No diagnostic files found")
for script in suites:
    expected = (script.parent / "checks.txt").read_text(encoding="utf-8")
    actual = subprocess.check_output(
        [sys.executable, str(script)], cwd=script.parent, text=True
    )
    if actual != expected:
        raise SystemExit("".join(unified_diff(
            expected.splitlines(True), actual.splitlines(True),
            fromfile="checks.txt", tofile=script.name,
        )))
    print(script.relative_to(root), "passed")
