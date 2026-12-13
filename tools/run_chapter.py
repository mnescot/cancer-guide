"""Run a chapter's companion code in notebook order, without Jupyter."""
import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from check import code_files  # noqa: E402

parser = argparse.ArgumentParser(description=__doc__)
root = Path(__file__).resolve().parents[1]
chapters = {int(p.parent.name[2:]) for p in (root / "companion").glob("ch[0-9][0-9]/lab.md")}
parser.add_argument("chapter", type=int, choices=sorted(chapters))
n = parser.parse_args().chapter
folder = root / "companion" / f"ch{n:02}"
os.chdir(folder)
os.environ.setdefault("MPLBACKEND", "Agg")
namespace = {"__name__": "__main__"}
for file in code_files(folder):
    print(f"\n--- {file.name}")
    exec(compile(file.read_text(), str(file), "exec"), namespace)
