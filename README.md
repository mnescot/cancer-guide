# AI for Cancer Research and Clinical Care

[**Read the book (PDF)**](AI-for-Cancer-Research-and-Clinical-Care.pdf) · [Course syllabus](COURSE.md) · [Start with the Chapter 2 lab](companion/ch02/lab.ipynb)

<a href="AI-for-Cancer-Research-and-Clinical-Care.pdf"><img src="manuscript/cover.png" alt="Book cover: AI for Cancer Research and Clinical Care, third edition" width="226" align="right"></a>

**Third edition · Graduate textbook · 1,096 pages · 30 chapters, each with a runnable lab**

*Methods, Platforms and Practice for Developers, Data Scientists and Clinicians*

A textbook on building, evaluating and operating AI for oncology, written for developers and data scientists, computational researchers, clinical analysts and clinicians. It starts from the disease and from first principles of machine learning, and works through clinical data, validation, screening, survival, genomics, single-cell and multi-omics, radiology, pathology, language and multimodal models, drug discovery and development, decision support, surgery and radiation, cellular therapy, trials and causal inference, survivorship, visualization, the three major cloud platforms, privacy, operations, and the use of AI research workbenches.

Every chapter has learning objectives, worked numerical examples, a guided lab, a summary, key terms, exercises with selected solutions, and further reading. The scope follows the range of care and research at eight leading US cancer centers (Appendix D).

<br clear="right">

## What is in this repository

| Path | Contents |
|---|---|
| [`AI-for-Cancer-Research-and-Clinical-Care.pdf`](AI-for-Cancer-Research-and-Clinical-Care.pdf) | The typeset book |
| [`companion/chNN/`](companion/) | Code and a Jupyter notebook for each chapter |
| [`manuscript/`](manuscript/) | The book's Markdown source, figures, references and structure |
| [`tools/`](tools/) | Scripts that check the code and manuscript and build the PDF |
| [`COURSE.md`](COURSE.md) | A fourteen-week syllabus |
| [`REVIEW.md`](REVIEW.md) | What this edition changed, how it was checked and what was not |
| [`REFERENCES.md`](REFERENCES.md) | Every cited source with a record of what was verified |

## Run a lab

The labs use small synthetic datasets generated in the code. They need no patient data, GPU, cloud account or network access, and each runs in seconds.

```bash
git clone https://github.com/mnescot/cancer-guide.git
```

```bash
cd cancer-guide
```

```bash
python -m venv .venv && source .venv/bin/activate
```

```bash
pip install -r requirements.txt
```

```bash
python tools/run_chapter.py 2
```

For notebooks, also install the development requirements and JupyterLab:

```bash
pip install -r requirements-dev.txt jupyterlab
```

```bash
jupyter lab companion/ch02/lab.ipynb
```

Python 3.11 or later is required. All 30 notebooks were tested with Python 3.12. The previous 29-chapter edition was also tested with Python 3.13 and the versions pinned in `requirements.txt`. Within a chapter the files share one namespace and run in the order the lab uses them (`example.py`, `explore.py`, then the `recipe_*.py` files). Use `tools/run_chapter.py` or the notebook to run them together.

## Chapters

### Part I: Foundations

| Chapter | Text | Notebook | Code |
|---|---|---|---|
| 1 · Cancer for Computational Readers: Biology, Care and Data | [Markdown](manuscript/ch01.md) | [Lab](companion/ch01/lab.ipynb) | [Files](companion/ch01/) |
| 2 · Machine Learning Foundations for Oncology | [Markdown](manuscript/ch02.md) | [Lab](companion/ch02/lab.ipynb) | [Files](companion/ch02/) |
| 3 · Framing the Clinical Question | [Markdown](manuscript/ch03.md) | [Lab](companion/ch03/lab.ipynb) | [Files](companion/ch03/) |
| 4 · Clinical Data: Records, Standards and Time | [Markdown](manuscript/ch04.md) | [Lab](companion/ch04/lab.ipynb) | [Files](companion/ch04/) |
| 5 · Frameworks, Libraries and Honest Validation | [Markdown](manuscript/ch05.md) | [Lab](companion/ch05/lab.ipynb) | [Files](companion/ch05/) |

### Part II: Risk, Screening and Time

| Chapter | Text | Notebook | Code |
|---|---|---|---|
| 6 · Screening and Early Detection at Low Prevalence | [Markdown](manuscript/ch06.md) | [Lab](companion/ch06/lab.ipynb) | [Files](companion/ch06/) |
| 7 · Survival Analysis and Competing Risks | [Markdown](manuscript/ch07.md) | [Lab](companion/ch07/lab.ipynb) | [Files](companion/ch07/) |

### Part III: Molecular and Imaging Data

| Chapter | Text | Notebook | Code |
|---|---|---|---|
| 8 · Cancer Genomics: Tumor Genomes and Inherited Risk | [Markdown](manuscript/ch08.md) | [Lab](companion/ch08/lab.ipynb) | [Files](companion/ch08/) |
| 9 · Single-Cell and Spatial Omics | [Markdown](manuscript/ch09.md) | [Lab](companion/ch09/lab.ipynb) | [Files](companion/ch09/) |
| 10 · Multi-Omics Integration | [Markdown](manuscript/ch10.md) | [Lab](companion/ch10/lab.ipynb) | [Files](companion/ch10/) |
| 11 · Radiology and Medical Imaging AI | [Markdown](manuscript/ch11.md) | [Lab](companion/ch11/lab.ipynb) | [Files](companion/ch11/) |
| 12 · Computational Pathology and Whole-Slide Images | [Markdown](manuscript/ch12.md) | [Lab](companion/ch12/lab.ipynb) | [Files](companion/ch12/) |

### Part IV: Language and Multimodal Models

| Chapter | Text | Notebook | Code |
|---|---|---|---|
| 13 · Language Models for Clinical Text | [Markdown](manuscript/ch13.md) | [Lab](companion/ch13/lab.ipynb) | [Files](companion/ch13/) |
| 14 · Multimodal Foundation Models | [Markdown](manuscript/ch14.md) | [Lab](companion/ch14/lab.ipynb) | [Files](companion/ch14/) |

### Part V: Therapeutic Discovery and Development

| Chapter | Text | Notebook | Code |
|---|---|---|---|
| 15 · AI for Drug Discovery | [Markdown](manuscript/ch15.md) | [Lab](companion/ch15/lab.ipynb) | [Files](companion/ch15/) |
| 16 · Drug Development and Safety Surveillance | [Markdown](manuscript/ch16.md) | [Lab](companion/ch16/lab.ipynb) | [Files](companion/ch16/) |

### Part VI: AI in Clinical Practice

| Chapter | Text | Notebook | Code |
|---|---|---|---|
| 17 · Precision Oncology and Clinical Decision Support | [Markdown](manuscript/ch17.md) | [Lab](companion/ch17/lab.ipynb) | [Files](companion/ch17/) |
| 18 · Surgery and Radiation Oncology | [Markdown](manuscript/ch18.md) | [Lab](companion/ch18/lab.ipynb) | [Files](companion/ch18/) |
| 19 · Hematologic Malignancies and Cellular Therapy | [Markdown](manuscript/ch19.md) | [Lab](companion/ch19/lab.ipynb) | [Files](companion/ch19/) |
| 20 · Clinical Trials and Causal Evidence | [Markdown](manuscript/ch20.md) | [Lab](companion/ch20/lab.ipynb) | [Files](companion/ch20/) |
| 21 · Survivorship, Supportive Care and Patient-Reported Outcomes | [Markdown](manuscript/ch21.md) | [Lab](companion/ch21/lab.ipynb) | [Files](companion/ch21/) |
| 22 · Visualization for Clinical Review | [Markdown](manuscript/ch22.md) | [Lab](companion/ch22/lab.ipynb) | [Files](companion/ch22/) |

### Part VII: Cloud Platforms, Privacy and Operations

| Chapter | Text | Notebook | Code |
|---|---|---|---|
| 23 · AWS for Reproducible Oncology AI | [Markdown](manuscript/ch23.md) | [Lab](companion/ch23/lab.ipynb) | [Files](companion/ch23/) |
| 24 · Azure for Governed Model Delivery | [Markdown](manuscript/ch24.md) | [Lab](companion/ch24/lab.ipynb) | [Files](companion/ch24/) |
| 25 · Google Cloud for Cohort Analytics | [Markdown](manuscript/ch25.md) | [Lab](companion/ch25/lab.ipynb) | [Files](companion/ch25/) |
| 26 · Privacy and Federated Learning | [Markdown](manuscript/ch26.md) | [Lab](companion/ch26/lab.ipynb) | [Files](companion/ch26/) |
| 27 · Monitoring, MLOps and Clinical Governance | [Markdown](manuscript/ch27.md) | [Lab](companion/ch27/lab.ipynb) | [Files](companion/ch27/) |

### Part VIII: Capstone

| Chapter | Text | Notebook | Code |
|---|---|---|---|
| 28 · Capstone: The Morning Review Queue | [Markdown](manuscript/ch28.md) | [Lab](companion/ch28/lab.ipynb) | [Files](companion/ch28/) |

### Part IX: Working with an AI Research Workbench

| Chapter | Text | Notebook | Code |
|---|---|---|---|
| 29 · Using Claude Science for Cancer Research | [Markdown](manuscript/ch29.md) | [Lab](companion/ch29/lab.ipynb) | [Files](companion/ch29/) |
| 30 · Using Codex and the Life Science Research Plugin | [Markdown](manuscript/ch30.md) | [Lab](companion/ch30/lab.ipynb) | [Files](companion/ch30/) |

The [Chapter 30 notebook](companion/ch30/lab.ipynb) runs offline with no plugin or account. It explores incomplete searches, duplicate trial reports, and how revised counts affect a research decision. The separate [client replay](companion/ch30/README.md) tests the documented plugin behavior against synthetic responses.

The book also contains a Preface, an Introduction, Appendix A (notation and mathematics), Appendix B (software environment), Appendix C (course guide), Appendix D (reference centers and disease sites), collected solutions, a glossary, references and an index.

## Check and rebuild

```bash
pip install -r requirements-dev.txt
```

```bash
python tools/manuscript.py        # structure, numbering, citations, listing sync
```

```bash
python tools/check.py             # execute every notebook from a clean kernel
```

```bash
python tools/check_results.py && python tools/check_review.py && python tools/evidence.py
```

Typesetting additionally needs [pandoc](https://pandoc.org) 3+, Node.js 20+ and Playwright's Chromium:

```bash
npm install && npx playwright install chromium
```

```bash
python tools/figures.py && python tools/build_book.py --strict && python tools/verify_pdf.py
```

If you already have a compatible Chromium build, set `CHROMIUM_EXECUTABLE_PATH` to its executable for the print step. Otherwise Playwright uses its default build.

After editing a `lab.md` or a companion file, run `python tools/check.py --generate NN` to rebuild that notebook and `python tools/manuscript.py NN --write-listings` to copy the code into the chapter. [`manuscript/STYLE.md`](manuscript/STYLE.md) is the guide for authors.

## Scope and limitations

This is an educational work drafted and revised with AI assistance. It has **not** received independent clinical peer review. It is not a clinical protocol, gives no medical advice, and its code must not be used to diagnose, triage, select therapy or guide care. All patients, hospitals and results in the examples are simulated; "Wexcombe Cancer Center" is fictional. Keep real patient data out of the notebooks.

The eight cancer centers named in the book frame its scope only. Nothing describes their systems or practice, and no affiliation or endorsement is implied.

Source verification is partial: see [REFERENCES.md](REFERENCES.md) for which citations were matched to bibliographic records and which remain unchecked, and [REVIEW.md](REVIEW.md) for the full list of what was and was not verified. Cloud services, regulations, guidelines and the research tools described in Chapters 29 and 30 change; confirm details against current primary sources.
