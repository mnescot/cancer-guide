# Author and editor guide

This guide describes how chapters of *AI for Cancer Research and Clinical Care* are written and formatted. It exists because the first two editions were assembled from one-page essays, and read that way: concepts appeared without introduction, sections did not connect, and the argument of a chapter was hard to follow. Every rule below serves one goal. A motivated graduate student from *either* side of the field (a software engineer who has never seen a pathology report, or an oncology fellow who has never trained a model) should be able to read a chapter from start to finish, alone, and come away able to do something new.

## 1. Who we are writing for

The book has four audiences: developers and data scientists, computational researchers, clinical analysts, and clinicians. No reader has all the background. Therefore:

- **Define every technical term at first use, in a full sentence, in bold.** This applies to clinical terms (*adjuvant therapy*, *minimal residual disease*) and computational ones (*embedding*, *idempotent*) alike. A term defined in an earlier chapter gets a brief reminder and a pointer ("censoring, introduced in Chapter 7") the first time it reappears in a chapter.
- **Explain why before how.** Before a method, say what problem it solves and what goes wrong without it. Before an equation, say in words what it will express. After it, interpret each symbol and work a small numerical case.
- **Prefer one worked example followed through to many passing ones.** Numbers should be small enough to check by hand.
- **Never assume the reader has read the chapters out of order,** but do not repeat a full explanation either: remind, then refer.

## 2. Voice

- Expository prose in full paragraphs. A paragraph develops one idea: a topic sentence, support, and a sentence that carries the reader to the next paragraph. Avoid strings of short imperative sentences ("Count the false alarms. Freeze the list. Record overrides."); that staccato is the main fault this revision removes. Turn instructions into reasoning: say what to do, why, and what it protects against.
- First person plural ("we") for the shared line of reasoning; second person ("you") for instructions in labs and exercises. Present tense. American spelling. Serial comma optional but be consistent within a chapter.
- Plain, precise words. No hype ("revolutionary", "game-changing", "unlock"), no filler ("it is important to note that"), no rhetorical throat-clearing. Do not use em dashes as a habit; use commas, colons, parentheses or a new sentence.
- **Transitions are mandatory.** Each numbered section opens by linking to what came before ("The previous section fixed the prediction time; we now need an outcome that can be observed after it") and the last paragraph of a section should set up the next. Each chapter opens by connecting to the previous chapter and closes ("Summary" and the final sentences before it) by pointing to the next.
- Be honest about evidence. Distinguish what is established, what is plausible, and what is our teaching simulation. Do not state performance numbers for published models unless the cited source in `sources.tsv` supports them; describe what a study did rather than quoting figures from memory. Do not invent citations, product features, API parameters or regulatory requirements. If you are not sure a library call or cloud API parameter exists, check it (install the package and inspect it) or leave it out.
- Clinical content is educational. Never write text that could be read as a treatment recommendation for an individual. Regulatory statements name the document and jurisdiction and tell the reader to check the current version.

## 3. Anatomy of a chapter

Target length is **7,000 to 9,500 words** as counted by `python tools/manuscript.py NN` (everything outside code blocks, including exercises and solutions), which typesets to roughly 25 to 32 pages. Every chapter file `manuscript/chNN.md` has exactly this structure (the build checks it):

```text
# Chapter Title                      (no number; the file name supplies it)

Opening: 2-4 paragraphs, no heading. Start with a concrete scenario (a patient,
a team, a failed project), state the question the chapter answers, say why it
matters, link back to the previous chapter, and end with a roadmap paragraph
("Section N.1 ... Section N.2 ...").

## Learning objectives
After working through this chapter, you will be able to:
- 4 to 7 bullets, each starting with a measurable verb (explain, derive,
  implement, evaluate, critique, design).

## N.1 First numbered section
## N.2 ...                           (5 to 9 numbered sections; ### N.2.1 allowed)
## N.k Emerging directions           (where the field is going; dated; cautious)
## N.m Hands-on lab: <title>         (walk through the companion code)

## Summary
A short connecting paragraph, then 5-8 bullets of take-aways, then one or two
sentences that hand over to the next chapter.

## Key terms
- **term**: one-sentence definition.     (8-15 entries; these build the Glossary)

## Exercises
**N.1** ...                          (8-12 exercises; see section 6)

## Solutions to selected exercises
**N.2** ...                          (worked solutions for about half)

## Further reading
- Annotated entries, each citing a source key: what it is and why to read it.
```

The *Emerging directions* section is where "cutting edge" material lives: foundation models, agents, new assay or platform capabilities, open research problems. Put a date on claims ("as of late 2026") and separate demonstrated capability from aspiration.

The *Hands-on lab* section explains the companion code for the chapter, listing by listing: what the code sets up, what each important line does, what output to expect, and what the result means for the chapter's argument. A reader should be able to follow it without running anything, and reproduce it exactly by running the notebook.

## 4. Formatting conventions

The manuscript is GitHub-flavored Markdown that also reads well on GitHub. The PDF build (`tools/build_book.py`) understands the following.

**Sections.** `## N.k Title` and `### N.k.j Title`, numbered by hand. Sentence case for titles.

**Mathematics.** LaTeX in `$...$` (inline) and `$$...$$` (display, on its own lines with a blank line before and after). Number an equation you refer to with `\tag{N.k}` and refer to it as "Equation N.k". Use KaTeX-compatible LaTeX only: `\frac`, `\sum`, `\hat`, `\mathbb{E}`, `\Pr`, `\text{...}`, `\begin{aligned}`, `\begin{cases}` are fine; no `\newcommand`, no `\label`, no `align` environment outside `aligned`. Do not put a `|` character inside inline math in a table cell (use `\mid`). Inline math must not start or end with a space and should not be immediately followed by a digit.

**Shared notation** (see Appendix A): features $x$, outcome $y \in \{0,1\}$, predicted probability $\hat{p}$, parameters $\theta$, loss $\ell$, prevalence $\pi$, sample size $n$, sensitivity $\text{Se}$, specificity $\text{Sp}$, event time $T$, censoring time $C$, survival function $S(t)$, hazard $h(t)$, cumulative incidence $F_k(t)$, potential outcomes $Y(1), Y(0)$, expectation $\mathbb{E}[\cdot]$, probability $\Pr(\cdot)$.

**Figures.** Each chapter has `manuscript/figures/chNN.py`, which draws its figures with matplotlib using `manuscript/figures/style.py` (read that file: it has the palette, `new_figure`, `curves`, `save`, and a `Diagram` class for box-and-arrow diagrams). Regenerate with `python tools/figures.py NN`. Include a figure on a line by itself:

```markdown
![Figure 7.2: Cumulative incidence of relapse and of death without relapse. The curves sum to one minus event-free survival.](figures/ch07-cumulative-incidence.svg)
```

Every figure is numbered `N.k` in order, has a caption that can be understood on its own, and is referred to in the text *before* it appears ("Figure 7.2 shows..."). Aim for 3 to 6 figures per chapter, of which at least one is a conceptual diagram (a pipeline, an architecture, a timeline). Look at every figure you generate (open the SVG or convert to PNG) and fix overlapping or clipped text. Figures must be legible in greyscale: vary line style and markers, not only color.

**Tables.** A caption paragraph, a blank line, then a pipe table. At most about five columns of short text.

```markdown
**Table 7.1** Three ways an observation can end.

| Outcome | Recorded as | Contributes to |
|---|---|---|
| Relapse | event of interest | numerator and risk set |
```

**Code.** Fenced blocks with a language (`python`, `sql`, `bash`, `json`, `text`). Lines at most **80 columns**. A listing that reproduces a companion file is preceded by a caption and a marker comment, and must match the file exactly (run `python tools/manuscript.py NN --write-listings` to copy the file contents in; a line range `#L10-L42` is allowed):

````markdown
**Listing 7.1** Kaplan-Meier estimate from first principles (`companion/ch07/example.py`).

<!-- listing: companion/ch07/example.py -->
```python
...
```
````

Short illustrative snippets that are not companion files need no marker, but must be correct; say in the text when a snippet is a template that has not been run against a live service (cloud API calls, for example).

**Callouts** use GitHub alert syntax. The PDF renders them as labelled boxes: `NOTE` = Note, `TIP` = Practice tip, `IMPORTANT` = Key idea, `WARNING` = Common pitfall, `CAUTION` = Clinical caution. Use two to five per chapter, not more. Start the body with a bold phrase that names the point.

```markdown
> [!WARNING]
> **Censoring is not the absence of an event.** Dropping censored patients ...
```

**Worked examples** are blockquotes whose first line starts `> **Worked example N.k: Title.**`. Use them for hand calculations; two to four per chapter.

**Citations.** `[@KEY]` or `[@KEY1; @KEY2]`, where the key is in `manuscript/sources.tsv`. To cite something not yet listed, add a line to `manuscript/sources.d/chNN.tsv` in the form `KEY|Authors. Title. Venue (Year).|doi.org/...` (URL without `https://`). Only add sources you are confident exist with those bibliographic details; prefer landmark papers, standards and official documentation. Keys are uppercase letters and digits.

**Cross-references.** Write "Chapter 7", "Section 7.3", "Figure 7.2", "Table 7.1", "Listing 7.1", "Equation 7.4", "Exercise 7.5", "Worked example 7.1", "Appendix A". The build links them and reports any that do not exist.

## 5. Companion code

`companion/chNN/` holds the chapter's code: `example.py` (the core demonstration), `explore.py` (a variation that reuses its variables), optional `recipe_*.py` files (further implementations), and `lab.md`, the narrative from which `lab.ipynb` is generated. In `lab.md`, a line `{{ example.py }}` becomes a code cell with that file and `{{ attempt }}` an empty cell for the reader.

- All data are synthetic and generated in the code with a fixed seed. No downloads, credentials, GPUs or patient data.
- Code must run on Python 3.12 with the packages in `requirements.txt` in well under a minute per chapter.
- Code is written to be read: descriptive names, short functions, comments that explain intent, `assert` statements that state what the result must satisfy.
- `tools/check_results.py` and `tools/check_review.py` import variables and functions from existing companion files. Do not rename or remove existing names or change printed results without updating those checks.
- After any change: `python tools/check.py --generate NN` (rebuilds and executes the notebook) and `python tools/run_chapter.py NN`.

## 6. Exercises

Each chapter has 8 to 12 exercises that climb from recall to design. Mix the types and label nothing by difficulty; order them from easier to harder:

- *Check your understanding*: explain, distinguish, find the flaw.
- *Calculate*: a hand computation with given numbers.
- *Code*: modify or extend the companion lab; state what output to report.
- *Design and critique*: an open problem for discussion or a written memo, often asking for a study design or a critique of a described study.

Provide worked solutions for roughly half, including every calculation exercise. A solution shows the reasoning, not only the answer.

## 7. The running case

Chapters share one fictional institution, **Wexcombe Cancer Center**, and one recurring service problem introduced in the Introduction and Chapter 3: each morning at 08:00 a nurse-led team can make a small number of follow-up calls (three, in the smallest version) to patients discharged from the oncology service in the previous 24 hours, and the team wants to know which calls would prevent unplanned acute-care visits within seven days. Chapter 28 builds this service end to end. Use the running case when it illuminates the chapter's topic; do not force it. Other examples should be equally concrete and clearly fictional. Do not present any example as the practice of a real institution.

## 8. Book map

A chapter may rely on concepts from earlier chapters (with a reminder and cross-reference) and should point forward where a later chapter develops an idea. "Home" concepts are defined in the chapter listed and only recalled elsewhere.

| Ch. | Title | Home concepts |
|---|---|---|
| 1 | Cancer for Computational Readers: Biology, Care and Data | hallmarks of cancer; somatic vs germline; oncogenes and tumor suppressors; histology, grade, TNM stage; biomarkers; treatment modalities and intent (curative, adjuvant, neoadjuvant, palliative); lines of therapy; care continuum; tumor board; endpoints (OS, PFS, response); the data modalities of oncology; research vs care; regulation in outline (HIPAA, IRB, software as a medical device) |
| 2 | Machine Learning Foundations for Oncology | supervised learning; loss and empirical risk; logistic regression; gradient descent; overfitting, regularization, train/validation/test; discrimination (ROC AUC) vs calibration; proper scoring rules (Brier, log loss); neural networks, CNNs, transformers and attention; embeddings; self-supervised pretraining and foundation models; fine-tuning; description vs prediction vs causal questions; potential outcomes; the observation process and label noise; distribution shift |
| 3 | Framing the Clinical Question | decision, action, user, time of prediction; unit of analysis; risk vs benefit vs feasibility; capacity-constrained ranking; baselines and comparators; replay and silent evaluation; estimand; reporting guidelines (TRIPOD+AI, DECIDE-AI) |
| 4 | Clinical Data: Records, Standards and Time | EHR structure; FHIR, OMOP, mCODE; event time vs release time; revisions and corrections; point-in-time joins; temporal leakage; cohort and index date |
| 5 | Frameworks, Libraries and Honest Validation | the Python stack (scikit-learn, PyTorch, MONAI, Hugging Face, Scanpy, lifelines/scikit-survival); pipelines; grouped, temporal and site splits; nested cross-validation; group leakage; the bootstrap; reproducibility |
| 6 | Screening and Early Detection at Low Prevalence | Bayes' rule at low prevalence; PPV and NPV; thresholds; decision curves and net benefit; lead-time, length and overdiagnosis bias; verification bias; calibration in practice |
| 7 | Survival Analysis and Competing Risks | censoring; hazard; Kaplan-Meier; Cox model; concordance; competing risks and cumulative incidence; landmarking and immortal time; time-dependent Brier score |
| 8 | Cancer Genomics: Tumor Genomes and Inherited Risk | sequencing and variant calling; VAF; panels vs exome vs genome; TMB, MSI, signatures; variant interpretation (ClinVar, AMP/ASCO/CAP tiers); assay coverage and "not tested" vs "negative"; germline findings and families |
| 9 | Single-Cell and Spatial Omics | scRNA-seq workflow; AnnData; normalization, clustering, annotation; donor as the unit of replication; pseudobulk; multiple testing and FDR; spatial transcriptomics; cell foundation models |
| 10 | Multi-Omics Integration | early, intermediate and late fusion; missing modalities; batch effects; factor models (MOFA); proteogenomics (CPTAC); evaluating added value of a modality |
| 11 | Radiology and Medical Imaging AI | DICOM; voxel geometry and physical coordinates; registration; segmentation and U-Net; Dice and surface metrics; radiomics; promptable segmentation; reader studies |
| 12 | Computational Pathology and Whole-Slide Images | whole-slide image pyramids; tiling; stain variation; multiple-instance learning; attention pooling; pathology foundation models; slide-level vs region-level validation |
| 13 | Language Models for Clinical Text | tokens and LLMs; clinical NLP tasks; retrieval-augmented generation; grounding and citation; abstention; structured extraction; evaluation; agents and tool use |
| 14 | Multimodal Foundation Models | contrastive learning (CLIP, InfoNCE); temperature; zero-shot classification and retrieval; vision-language models in pathology and radiology; fusion with clinical data |
| 15 | AI for Drug Discovery | target identification; molecular representations (SMILES, fingerprints, graphs); property prediction; scaffold splits; virtual screening and enrichment; structure prediction; generative design; evidence ranking |
| 16 | Drug Development and Safety Surveillance | trial phases; dose finding; adverse-event grading (CTCAE); spontaneous reports; disproportionality (reporting odds ratio); deduplication; signal vs causation |
| 17 | Precision Oncology and Clinical Decision Support | molecular tumor board; knowledge bases and evidence levels; matching variants to therapies and trials; decision-support design; human factors and automation bias; regulatory boundaries for CDS |
| 18 | Surgery and Radiation Oncology | contouring and auto-segmentation in treatment planning; dose-volume histograms; adaptive radiotherapy; surgical data science; geometric vs dosimetric vs clinical evaluation |
| 19 | Hematologic Malignancies and Cellular Therapy | leukemia, lymphoma, myeloma in outline; flow cytometry and MRD; transplant and CAR-T; CRS and ICANS; multi-state models; early-warning alerts |
| 20 | Clinical Trials and Causal Evidence | randomization; estimands (ICH E9(R1)); eligibility criteria and trial matching; target trial emulation; confounding; inverse probability weighting and effective sample size; external controls |
| 21 | Survivorship, Supportive Care and Patient-Reported Outcomes | PRO instruments (PRO-CTCAE, PROMIS); missing-data mechanisms (MCAR, MAR, MNAR); mode effects; remote symptom monitoring; equity in measurement |
| 22 | Visualization for Clinical Review | perceptual principles; showing uncertainty (Wilson intervals); calibration and survival displays; accessibility; dashboards and provenance |
| 23 | AWS for Reproducible Oncology AI | cloud building blocks (object storage, compute, identity); shared responsibility; S3, IAM, KMS, SageMaker, Batch, HealthLake/HealthImaging; idempotency, leases and fencing tokens; cost |
| 24 | Azure for Governed Model Delivery | Entra ID and managed identities; Azure Machine Learning jobs, environments, registries; Azure Health Data Services; artifact provenance; deployment gates |
| 25 | Google Cloud for Cohort Analytics | BigQuery; partitioning and cost control; parameterized queries and dry runs; Cloud Healthcare API; Vertex AI; reproducible cohort definitions |
| 26 | Privacy and Federated Learning | de-identification; re-identification risk and k-anonymity; differential privacy; federated averaging; secure aggregation; site heterogeneity |
| 27 | Monitoring, MLOps and Clinical Governance | data, label and concept drift; monitoring statistics; alerting; change control and rollback; incident response; governance committees; lifecycle regulation |
| 28 | Capstone: The Morning Review Queue | integrates all of the above |
| 29 | Using Claude Science for Cancer Research | AI research workbench; agent; skills, connectors, plugins; artifacts and provenance; the reviewer (consistency vs validity); the data boundary (no PHI, not for clinical use); design effect; packaging methods as skills |
| 30 | Using Codex and the Life Science Research Plugin | Search scope, typed identifiers, coverage checks, report linkage, independent replication, and controlled updates |

The three cloud chapters (23 to 25) share one workload: a regional research network that receives 12,000 synthetic study summaries overnight and must publish one consistent scored release by 07:00. Chapter 23 introduces cloud concepts from scratch and studies execution and retries; Chapter 24 studies identity, environments and governed promotion; Chapter 25 studies analytics, query reproducibility and cost.
