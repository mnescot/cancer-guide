# The Companion Repository and Software Environment

This appendix explains how the companion repository is organized, how to set up the environment for the labs, and how the book itself is built from source.

## B.1 Layout of the repository

The repository is at <https://github.com/mnescot/cancer-guide>.

```text
AI-for-Cancer-Research-and-Clinical-Care.pdf   the book
companion/chNN/                                code and notebook, by chapter
    example.py, explore.py, recipe_*.py        the listings
    lab.md                                     the guided lab, as Markdown
    lab.ipynb                                  the notebook built from lab.md
manuscript/                                    the book's source
    chNN.md, preface.md, appendix-*.md         text
    figures/chNN.py, figures/*.svg             figure code and output
    sources.tsv, index.tsv, book.toml          references, index, structure
tools/                                         build and checking scripts
requirements.txt, requirements-dev.txt         Python dependencies
package.json                                   typesetting dependencies
```

Every chapter directory has the same structure. The Python files are the numbered listings of the chapter, in the order in which the lab uses them. They share one namespace: later files use names defined by earlier ones, exactly as the cells of the notebook do, so they are meant to be run in sequence and not imported separately.

## B.2 Setting up

The labs need Python 3.11 or later. Create an isolated environment and install the pinned dependencies:

```bash
git clone https://github.com/mnescot/cancer-guide.git
cd cancer-guide
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

To use the notebooks, also install the development requirements and start Jupyter:

```bash
pip install -r requirements-dev.txt jupyterlab
jupyter lab companion/ch02/lab.ipynb
```

The labs make no network requests, read no files outside the repository, and need no GPU. Each runs in a few seconds; the longest take under a minute on a laptop.

## B.3 Tested versions

The code in this edition was run with the versions in Table B.1. Later versions will usually work. Where a result depends on a random number generator, small numerical differences between versions are possible; the assertions in the code allow for them.

**Table B.1** Software versions with which the companion code was tested.

| Component | Version |
|---|---|
| Python | 3.13 |
| NumPy | 2.3.5 |
| SciPy | 1.17.0 |
| scikit-learn | 1.8.0 |
| Matplotlib | 3.10.8 |
| PyTorch (CPU build) | 2.9.1 |

Several chapters discuss libraries that the labs deliberately do not require, among them MONAI, pydicom, OpenSlide, Scanpy, lifelines, scikit-survival, Hugging Face Transformers, RDKit, and the AWS, Azure and Google Cloud SDKs. Short examples of their use appear in the text, marked as templates. The labs reproduce the underlying logic with NumPy, SciPy, scikit-learn and PyTorch alone, so that every reader can run every lab. The optional `recipe_sdk_check.py` files in Chapters 23 to 25 validate request shapes against a cloud SDK if one is installed and skip cleanly if not. They never contact a cloud service.

## B.4 Running and checking the code

Run all the listings of one chapter in order from the command line:

```bash
python tools/run_chapter.py 7
```

Rebuild a chapter's notebook from its `lab.md` and execute it from a clean kernel:

```bash
python tools/check.py --generate 7
```

With no chapter number, `tools/check.py` executes every notebook. Two further scripts recompute selected results independently of the chapter code:

```bash
python tools/check_results.py
python tools/check_review.py
```

Assertions in the listings state the facts each example is meant to demonstrate. If you change a parameter and an assertion fails, that is information: it marks the point at which the lesson of the example no longer holds.

## B.5 Working through a lab

Each notebook follows the same pattern. An introduction states the question. A first cell runs the chapter's main example. An *Investigate* section asks you to predict a result before running the next cell. One or more extended examples follow. A *Debrief* summarizes what was shown, and a *Graduate problem* poses a calculation or design task with an empty cell for your attempt, followed by worked reasoning.

The notebooks contain synthetic data only. Do not add patient data to them, and do not adapt them for clinical use.

## B.6 Building the book

The book is written in Markdown and typeset to PDF by an open pipeline. In addition to the Python requirements, a build needs pandoc 3 or later, Node.js 20 or later, and the Chromium browser used by Playwright.

```bash
pip install -r requirements-dev.txt
npm install                      # KaTeX, fonts and Playwright
npx playwright install chromium  # once, if Chromium is not present
python tools/manuscript.py       # check every chapter's structure
python tools/figures.py          # regenerate figures from their code
python tools/build_book.py       # typeset the PDF
```

`tools/manuscript.py` verifies that every chapter has the required sections, that figures, tables, listings, equations and exercises are numbered consecutively, that every citation key exists, and that each listing in the text is identical to the corresponding companion file. `tools/build_book.py` converts the chapters to HTML with pandoc, resolves cross-references, assembles the contents, glossary, solutions, references and index, and prints the result to PDF with headless Chromium. Use `--only N` to typeset a single chapter as a draft and `--strict` to treat an unresolved cross-reference as an error. The file `manuscript/STYLE.md` documents the conventions for authors.

## B.7 Reporting problems

If a lab fails in the tested environment, or you find an error in the text, please open an issue in the repository with the chapter number, the command you ran and the full output.
