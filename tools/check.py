"""Build the chapter notebooks from companion/chNN/lab.md and run them.

Each lab.md is the narrative of a notebook. A line of the form {{ file.py }}
becomes a code cell holding that file; {{ attempt }} becomes an empty cell for
the reader's own work. Everything else becomes Markdown cells, split at headings.

    python tools/check.py              compare committed notebooks with their
                                       sources and execute them in fresh kernels
    python tools/check.py --generate   rewrite the notebooks first
    python tools/check.py 7 12         restrict either mode to some chapters
"""
from pathlib import Path
import os
import re
import sys
import nbformat as nb
from nbclient import NotebookClient

root = Path(__file__).resolve().parents[1]
os.environ.setdefault("MPLBACKEND", "Agg")
os.environ.setdefault("OMP_NUM_THREADS", "1")
ATTEMPT = "# Show your calculation here before reading the worked reasoning."


def cells(folder):
    """Yield ('markdown'|'code', text) pairs described by lab.md."""
    text = []

    def flush():
        block = "\n".join(text).strip()
        text.clear()
        if block:
            yield "markdown", block

    for line in (folder / "lab.md").read_text().splitlines():
        include = re.fullmatch(r"\{\{ (\S+) \}\}", line.strip())
        if include:
            yield from flush()
            yield "code", ATTEMPT if include[1] == "attempt" else (folder / include[1]).read_text().rstrip()
        elif line.startswith("## ") and text:
            yield from flush()
            text.append(line)
        else:
            text.append(line)
    yield from flush()


def code_files(folder):
    """Companion files in the order the notebook runs them."""
    return [folder / m for m in re.findall(r"^\{\{ (\S+\.py) \}\}$", (folder / "lab.md").read_text(), flags=re.M)]


def build(folder):
    n = folder.name[2:]
    made = [nb.v4.new_markdown_cell(t) if kind == "markdown" else nb.v4.new_code_cell(t) for kind, t in cells(folder)]
    for i, cell in enumerate(made):
        cell.id = f"ch{n}-cell-{i+1}"
    notebook = nb.v4.new_notebook(cells=made, metadata=dict(
        kernelspec=dict(name="python3", display_name="Python 3", language="python")))
    nb.validate(notebook)
    return notebook


def main():
    wanted = {int(a) for a in sys.argv[1:] if a.isdigit()}
    for folder in sorted((root / "companion").glob("ch[0-9][0-9]")):
        if wanted and int(folder.name[2:]) not in wanted:
            continue
        notebook = build(folder)
        dest = folder / "lab.ipynb"
        if "--generate" in sys.argv:
            nb.write(notebook, dest)
        else:
            assert nb.read(dest, as_version=4) == notebook, f"Regenerate {dest}"
        NotebookClient(notebook, kernel_name="python3", timeout=180,
                       resources={"metadata": {"path": str(folder)}}).execute()
        assert all(c.execution_count for c in notebook.cells if c.cell_type == "code")
        print(f"PASS {folder.name}", flush=True)


if __name__ == "__main__":
    main()
