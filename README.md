# AI for Cancer Research and Clinical Care

[**Read the book (PDF)**](AI-for-Cancer-Research-and-Clinical-Care.pdf) · [Download the PDF](https://github.com/mnescot/cancer-guide/raw/refs/heads/main/AI-for-Cancer-Research-and-Clinical-Care.pdf) · [Start the capstone](companion/ch26/lab.ipynb)

<a href="AI-for-Cancer-Research-and-Clinical-Care.pdf"><img src="manuscript/cover.png" alt="Book cover with a stylized tissue section and cell network" width="226" align="right"></a>

**Revised second edition · Graduate textbook · 279 pages · 26 chapters and labs**

Which three people should a nurse review when ten are flagged? How does a missing molecular assay change a prediction? Why can a model score well on a new slide yet fail at a new hospital?

This textbook pairs oncology questions with executable experiments for clinicians, analysts, computational researchers and developers. Each chapter includes a worked investigation of a choice that changes the conclusions, along with mathematical derivations, code, a graduate problem and its solution. The book includes 78 readings, a glossary and a linked subject index.

The final project trains a model on simulated discharges, compares two daily queues under a fixed capacity, bootstraps paired differences and measures the consequences of missing data. The distinction between finding events and preventing them runs throughout the book.

<br clear="right">

## Review and corrections

The [chapter review](REVIEW.md) explains the corrections, new material and remaining research questions. The [evidence record](REFERENCES.md) links each reading to the source material actually inspected. The PDF includes the same status labels.

Primary-source verification is incomplete. Relevant methods were checked in two original papers. Other entries identify 27 technical sources, 14 author records, 17 related sources and 18 pending checks. Verify clinical claims and guidance against current original publications before relying on them.

## Study or teach the course

- [Preface](manuscript/preface.md) and [introduction](manuscript/introduction.md) explain prerequisites, measurement, probability, representation learning and causal questions.
- [Fourteen-week syllabus](COURSE.md) connects seminar questions to labs and assessable work.
- [Project, journal club, examination and grading guide](manuscript/course.md) support an interdisciplinary course.
- [Capstone notebook](companion/ch26/lab.ipynb) adds paired tie-order experiments and a controlled study of outcome drift and missing measurements.

Each notebook includes a graduate problem, a space to attempt the calculation, worked reasoning and a further investigation. Try the problem before reading the solution.

## Run a lab

Use Python 3.12. The following commands target a Linux CPU environment. On other platforms, install the appropriate [PyTorch build](https://pytorch.org/get-started/locally/) first. No GPU, external records, credentials or cloud provisioning are needed for the examples.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.9.1
python -m pip install -r requirements.txt
python companion/ch01/example.py
python tools/run_chapter.py 26
```

For interactive study, install JupyterLab in that environment and open a notebook.

```bash
python -m pip install jupyterlab ipykernel
jupyter lab companion/ch26/lab.ipynb
```

Run cells in order. Each chapter's `example.py` is standalone. The `explore.py` and `recipe_*.py` files are subsequent cells and can depend on earlier variables. Use `tools/run_chapter.py` to run them together outside Jupyter. The visual lab displays its SVG in the notebook.

## Chapter directory


### Designing a study

| Chapter | Notebook | Python |
|---|---|---|
| 01 · Which decision will change? | [Lab](companion/ch01/lab.ipynb) | [Code](companion/ch01/) |
| 02 · Reconstructing the clinical record | [Lab](companion/ch02/lab.ipynb) | [Code](companion/ch02/) |
| 03 · Frameworks and honest splits | [Lab](companion/ch03/lab.ipynb) | [Code](companion/ch03/) |
| 04 · Screening at low prevalence | [Lab](companion/ch04/lab.ipynb) | [Code](companion/ch04/) |
| 05 · Survival and competing outcomes | [Lab](companion/ch05/lab.ipynb) | [Code](companion/ch05/) |

### Molecular and imaging data

| Chapter | Notebook | Python |
|---|---|---|
| 06 · Tumor genomes and inherited risk | [Lab](companion/ch06/lab.ipynb) | [Code](companion/ch06/) |
| 07 · Single cells in spatial context | [Lab](companion/ch07/lab.ipynb) | [Code](companion/ch07/) |
| 08 · Learning across omics layers | [Lab](companion/ch08/lab.ipynb) | [Code](companion/ch08/) |
| 09 · Radiology in physical coordinates | [Lab](companion/ch09/lab.ipynb) | [Code](companion/ch09/) |
| 10 · Whole-slide pathology | [Lab](companion/ch10/lab.ipynb) | [Code](companion/ch10/) |

### Learning across modalities

| Chapter | Notebook | Python |
|---|---|---|
| 11 · Language models with evidence | [Lab](companion/ch11/lab.ipynb) | [Code](companion/ch11/) |
| 12 · Multimodal foundation models | [Lab](companion/ch12/lab.ipynb) | [Code](companion/ch12/) |

### Discovery and clinical practice

| Chapter | Notebook | Python |
|---|---|---|
| 13 · Drug discovery and evidence ranking | [Lab](companion/ch13/lab.ipynb) | [Code](companion/ch13/) |
| 14 · Development and safety surveillance | [Lab](companion/ch14/lab.ipynb) | [Code](companion/ch14/) |
| 15 · Precision oncology at the tumor board | [Lab](companion/ch15/lab.ipynb) | [Code](companion/ch15/) |
| 16 · Surgery and radiation oncology | [Lab](companion/ch16/lab.ipynb) | [Code](companion/ch16/) |
| 17 · Hematology and cellular therapy | [Lab](companion/ch17/lab.ipynb) | [Code](companion/ch17/) |
| 18 · Clinical trials and causal evidence | [Lab](companion/ch18/lab.ipynb) | [Code](companion/ch18/) |
| 19 · Survivorship and supportive care | [Lab](companion/ch19/lab.ipynb) | [Code](companion/ch19/) |
| 20 · Visualization for clinical review | [Lab](companion/ch20/lab.ipynb) | [Code](companion/ch20/) |

### Cloud and governance

| Chapter | Notebook | Python |
|---|---|---|
| 21 · AWS for reproducible oncology AI | [Lab](companion/ch21/lab.ipynb) | [Code](companion/ch21/) |
| 22 · Azure for governed model delivery | [Lab](companion/ch22/lab.ipynb) | [Code](companion/ch22/) |
| 23 · Google Cloud for cohort analytics | [Lab](companion/ch23/lab.ipynb) | [Code](companion/ch23/) |
| 24 · Privacy and federated learning | [Lab](companion/ch24/lab.ipynb) | [Code](companion/ch24/) |
| 25 · Monitoring and clinical governance | [Lab](companion/ch25/lab.ipynb) | [Code](companion/ch25/) |

### Worked project

| Chapter | Notebook | Python |
|---|---|---|
| 26 · The morning review queue | [Lab](companion/ch26/lab.ipynb) | [Code](companion/ch26/) |

## Rebuild and verify

The PDF is composed from the Markdown chapter files, the extended essays, the Python examples and the tables in [manuscript](manuscript/). Source keys in the chapters map to [sources.tsv](manuscript/sources.tsv). The PDF build uses ReportLab and the Debian font packages `fonts-open-sans`, `fonts-noto-core` and `fonts-dejavu-core`. Install them at the paths used in [tools/book.py](tools/book.py) or adjust the font mapping.

```bash
python -m pip install -r requirements-dev.txt
python tools/check.py
python tools/check_results.py
python tools/check_review.py
python tools/evidence.py
python tools/book.py
python tools/verify_pdf.py
```

After changing the lab sources, run `python tools/check.py --generate` to regenerate and execute the notebooks. Without that flag it compares them with their sources and executes them in fresh kernels. The results check independently recomputes selected quantities from all 26 chapters. The review tests cover invalid inputs and revised worked examples. The evidence check reconciles all reading keys, statuses and bibliography destinations. The PDF check renders every page, checks glyphs, internal targets, contents and notebook paths, and checks external URL structure. It does not contact external sources.

## Scope and limitations

The eight reference centers frame the scope of the book. The exercises are independent and fictional. They do not describe the centers' implementations or imply endorsement. All labs use synthetic examples. Cloud request templates demonstrate payload construction only and have not been deployed. The reported model metrics describe specific simulations.

This AI-generated educational work has not received independent clinical peer review. Do not use these examples to diagnose, triage, select therapy or guide care. Validate current sources, clinical assumptions, data permissions, security controls, software versions and applicable oversight before undertaking any real study. Do not submit patient information in issues, pull requests or notebooks.
