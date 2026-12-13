"""Regenerate every figure in manuscript/figures from its chapter script.

    python tools/figures.py        all chapters
    python tools/figures.py 7 12   selected chapters
"""
import runpy
import sys
from pathlib import Path

folder = Path(__file__).resolve().parents[1] / "manuscript" / "figures"
sys.path.insert(0, str(folder))
wanted = {int(a) for a in sys.argv[1:] if a.isdigit()}
for script in sorted(folder.glob("ch[0-9][0-9].py")) + sorted(folder.glob("app*.py")):
    if wanted and (not script.stem[2:].isdigit() or int(script.stem[2:]) not in wanted):
        continue
    runpy.run_path(str(script), run_name="__main__")
    print("figures:", script.name)
