"""Run a chapter's companion code in notebook order, without Jupyter."""
import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from check import code_files  # noqa: E402

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("chapter", type=int, choices=range(1, 30))
n = parser.parse_args().chapter
folder = Path(__file__).resolve().parents[1] / "companion" / f"ch{n:02}"
os.chdir(folder)
os.environ.setdefault("MPLBACKEND", "Agg")
namespace = {"__name__": "__main__"}
for file in code_files(folder):
    print(f"\n--- {file.name}")
    exec(compile(file.read_text(), str(file), "exec"), namespace)
