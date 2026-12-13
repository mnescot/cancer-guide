"""Run a chapter and all its exercises just as in the notebook."""
import argparse
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("chapter", type=int, choices=range(1, 27))
n = parser.parse_args().chapter
folder = Path(__file__).resolve().parents[1] / "companion" / f"ch{n:02}"
namespace = {"__name__": "__main__"}
for file in [folder/"example.py", folder/"explore.py", *sorted(folder.glob("recipe*.py"))]:
    print(f"\n{file.name}")
    exec(compile(file.read_text(), str(file), "exec"), namespace)
print("\nDebrief\n"+(folder/"answer.md").read_text())
