"""Build chapter notebooks and execute every cell in a fresh Python kernel."""
from pathlib import Path
import os
import sys
import subprocess
import nbformat as nb
from nbclient import NotebookClient

root = Path(__file__).resolve().parents[1]
os.environ.setdefault("MPLBACKEND", "Agg")
os.environ.setdefault("OMP_NUM_THREADS", "1")
for src in sorted((root / "manuscript").glob("[0-9][0-9].md")):
    n = src.stem
    folder = root / "companion" / ("ch" + n)
    title, rest = src.read_text().split("\n", 1)
    lab = rest.split("---")[-1].split("Sources:")[0].strip()
    intro, question = lab.split("\n> ")
    code = (folder / "example.py").read_text().rstrip()
    extension = (folder / "explore.py").read_text().rstrip()
    subprocess.run([sys.executable, "example.py"], cwd=folder, check=True)
    md, py = nb.v4.new_markdown_cell, nb.v4.new_code_cell
    cells = [md(f"{title}\n\n**Chapter {n}** · Synthetic data only. Run in order.\n\n" + intro),
             py(code), md("### Investigate\n\n"+question), py(extension)]
    if n == "20":
        cells.append(py('from IPython.display import SVG, display\ndisplay(SVG(out.getvalue()))'))
    for recipe in sorted(folder.glob("recipe*.py")):
        cells.extend([md("### Extended example\n\n"+recipe.read_text().splitlines()[0][2:]),
                      py(recipe.read_text().rstrip())])
    questions = rest.split("## In depth\n")[1].split("\n---")[0].split("\n### ")
    assert len(questions) == 4, n
    case, solution, assignment = questions[1:]
    cells.append(md("### Debrief\n\n"+(folder/"answer.md").read_text().strip()))
    cells.extend([
        md("## Graduate problem\n\n### "+case.strip()),
        py("# Show your calculation here before reading the worked reasoning."),
        md("### "+solution.strip()),
        md("### "+assignment.strip()),
        md("**Your response**  \nState your assumptions and identify one observation that would change your conclusion.")
    ])
    for i, cell in enumerate(cells):
        cell.id = f"ch{n}-cell-{i+1}"
    notebook = nb.v4.new_notebook(cells=cells, metadata=dict(
        kernelspec=dict(name="python3", display_name="Python 3", language="python")))
    nb.validate(notebook)
    dest = folder / "lab.ipynb"
    if "--generate" in sys.argv:
        nb.write(notebook, dest)
    else:
        assert nb.read(dest, as_version=4) == notebook, f"Regenerate {dest}"
    NotebookClient(notebook, kernel_name="python3", timeout=80,
                   resources={"metadata": {"path": str(folder)}}).execute()
    assert all(c.execution_count for c in notebook.cells if c.cell_type=="code")
    print(f"PASS {n}", flush=True)
