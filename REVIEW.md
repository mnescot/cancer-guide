# Technical and editorial review

13 December 2026 · [Third edition](AI-for-Cancer-Research-and-Clinical-Care.pdf) · [Evidence for each reference](REFERENCES.md) · [Companion labs](companion/)

The current review covers the new closing chapter. The earlier third-edition restructuring and second-edition technical review follow, with chapter numbers as they were at the time.

All of this is AI-assisted work. Independent scientific and clinical peer review is outstanding.

## Chapter 30 and the expanded third edition

The baseline was the [29-chapter edition](https://github.com/mnescot/cancer-guide/tree/bba3102c95b99ed0791193dd410be2a728b255bb). The review focused on continuity, scientific scope, and reproducibility. Chapter 29 explains what a reviewer can infer from a workbench's execution record. The remaining gap was a check on what failed to enter that record in the first place. [Chapter 30](manuscript/ch30.md) follows Wexcombe's decision in Chapter 28, using the publications discussed in Chapter 21 as a question about trial identity. No new empirical claim about those publications is made.

- The new investigation separates the number of matches at the service, the records retrieved, the records displayed, and the independent comparisons represented. The invented study table deliberately reverses the sign of a mean difference when duplicate publication is addressed.
- Five new [technical references](REFERENCES.md#ref-codexrepo) identify the first-party Codex and Life Science Research materials inspected. The public plugin manifest at revision `31d70cc` reports version 1.0.3. The installed clients for Entrez, PMC Open Access, and ClinicalTrials.gov agreed with that source snapshot apart from a trailing newline in the local export.
- The environment blocked requests to NCBI and ClinicalTrials.gov, including on retry. The [optional replay](companion/ch30/README.md) exercises the reviewed client implementations against synthetic responses. It reproduces the limited Entrez preview denominator, registry continuation token, and parsed PMC error. It provides no live study results, availability guarantee, or validation of a clinical claim.
- The new notebook runs offline without a plugin. The example and its printed listings agree. The chapter checks also reproduce the effect of repeated reports and demonstrate how a consistent identifier substitution escapes a count check. All 30 notebooks ran from clean kernels under Python 3.12. Numerical spot checks and regression tests passed. The earlier source review remains partial.
- The course, introduction, chapter transition, index, references, and generated glossary and solutions now include the second workbench chapter. The print pipeline accepts an optional Chromium executable path. The build used the npm distribution `@sparticuz/chromium@153.0.0` with Playwright because the default browser download was unavailable.
- Chapter 30 occupies pages 969–1002 of the 1,096-page PDF. The strict build reported no overflowing blocks. Chromium joined words or repeated some bookmark labels at line breaks. The build now restores labels from the HTML headings. All 1,027 bookmarks match their headings, all bookmark destinations were preserved, and the PDF checks passed for 4,556 internal links, embedded fonts and residual markup.

## The third edition: what was restructured and why

**The problem.** The second edition was about 56,000 words in 26 chapters of roughly 1,600 words each, laid out one topic per page. Each chapter's material was split across four files (a core essay, an "extended" essay, a "frontier" note and figure captions) and assembled by position. The prose was compressed and imperative, core concepts were used before they were defined, there were no learning objectives, summaries or graded exercises, and there was no introduction to either oncology or machine learning for readers who lacked one of them. The chapters on frameworks and on the cloud platforms were thin relative to the brief.

**What changed.**

- *Two new foundation chapters.* Chapter 1 introduces cancer biology, diagnosis, staging, treatment, endpoints and data for computational readers. Chapter 2 builds machine learning from logistic regression to foundation models for clinical readers, and gives a formal home to the observation process and the distinction between description, prediction and causal questions. Former chapter *n* is now chapter *n* + 2.
- *Every chapter rewritten* as continuous, sectioned exposition with a fixed anatomy: an opening case, learning objectives, numbered sections in which each term is defined before use, hand-worked examples, an emerging-directions section, a guided lab, a summary, key terms, exercises with selected solutions, and annotated further reading. The four source files per chapter are merged into one. The book is now roughly 290,000 words in 1,056 pages.
- *Parts and transitions.* Chapters are grouped into nine parts with introductions; each chapter opens by placing itself in the sequence and closes by handing over to the next.
- *A closing chapter on AI research workbenches* (Chapter 29), using Claude Science as the example, written from the product documentation as read on 13 December 2026.
- *A rewritten Preface and Introduction*, four appendices (mathematics and notation, the software environment, a course guide, the reference centers and disease-site map), a generated glossary of key terms, collected solutions, and an index.
- *Expanded labs.* Each chapter keeps its original executable examples, with printed results unchanged, and gains new ones. The old `answer.md` files are folded into each `lab.md`, from which the notebooks are generated.
- *A new typesetting pipeline.* The hand-positioned ReportLab layout is replaced by Markdown, pandoc, KaTeX and headless Chromium, with numbered figures, tables, listings and equations, linked cross-references and running heads. Figures are regenerated from code in a consistent style.

**How it was checked.**

- `tools/manuscript.py` lints every chapter: required sections in order, consecutive numbering, known citation keys, code within 80 columns, and each listing identical to its companion file.
- `tools/check.py` regenerates every notebook and executes it from a clean kernel; `tools/check_results.py` and `tools/check_review.py` recompute selected results independently.
- `tools/build_book.py --strict` fails on any unresolved cross-reference; the print step reports mathematics that failed to render and blocks that overflow the page; `tools/verify_pdf.py` checks the outline, links, fonts and leftover markup.
- Figures and a sample of typeset pages from every chapter were inspected visually.

**What was not checked, and should be before relying on the text.**

- *Sources.* New references whose bibliographic details were matched to a PubMed record are marked **Citation** in [REFERENCES.md](REFERENCES.md); the article text was generally not read. References marked **Pending** were cited from memory. Statements about what a paper found should be confirmed against the paper.
- *Regulation and guidance.* Statements about HIPAA, FDA guidance, the EU AI Act, reporting guidelines and clinical grading systems are written cautiously and from general knowledge. They are pointers, not authorities.
- *Cloud services.* SDK request shapes in Chapters 23 to 25 were validated against installed client libraries where stated, and nothing was run against a live cloud account. Service names and features change.
- *Library snippets.* Short examples using libraries outside the pinned requirements (MONAI, pydicom, Scanpy and others) are marked as templates; several were run on synthetic inputs in a scratch environment, some were checked by signature only.
- *Claude Science.* Chapter 29 reflects the vendor's documentation on one date, during a product transition, and was not written from hands-on use of the product.
- *Length.* Several chapters exceed the style guide's target length after trimming.
- *Clinical review.* None. The book is educational and is not a clinical protocol.

## Findings carried forward from the review of the second edition

*Chapter numbers in the remainder of this file are second-edition numbers. Add 2 to obtain the chapter in the third edition (for example, "Chapter 5" below is now Chapter 7).* The baseline was the [second edition at f51d244](https://github.com/mnescot/cancer-guide/tree/f51d24446de006c0dce14f382de17e7e4858036e).

### What changed the interpretation

**A correction can invalidate a result without deleting it.** In Chapter 2 both the Python and SQL examples used to filter on the clinical event date before choosing the authoritative version. If a visible correction moves that date into the future, the old result can reappear. The order is now visibility, authority, eligibility. The notebook reproduces the failure scenario and the regression check tests both implementations against expected answers independent of either implementation.

**A competing death is different from missing follow-up.** The general survival tutorial in reading 11 supports right-censored survival evaluation. It does not establish the relapse-specific score. Chapter 5 now identifies that boundary, gives the five contributions to a score of 0.34 and links the separate implementation in reading 77. Early censoring at a tied event time follows the stated convention. The teaching function rejects censoring exactly at the horizon. Chapter 17 also corrects the inference that remission observed at two visits implies continuous remission.

**The unit of evaluation changes the claim.** The study authors’ 87.3% figure in Chapter 18 refers to annotated patient–criterion pairs. The new example of 28 timely deliveries out of 50 reviewable pairs is fictional. In Chapter 26 the 29 additional covered events arise entirely from 51 versus 22 events among the two groups of 85 discordant selections. Correcting 29 of the 63 apparent negatives in the baseline-only group would erase the difference if nothing else changed. Resampling the observed days cannot establish the extent of missing outcomes or the effect of calling patients.

### Evidence coverage

All 76 previous entries retain their numbers. New entries 77 and 78 support competing-risk scoring and multiple testing. The [evidence record](REFERENCES.md) identifies the actual material inspected, a checkable claim, and a limit for each entry. The source number and status in the PDF correspond to that record.

| What was available | Entries | Scope of review |
|---|---:|---|
| Original paper | 2 | CLIP §2.2 and Figure 3, and federated averaging equation 1 and Algorithm 1 |
| Technical source | 27 | Relevant original code, standards text, manuals and provider API definitions |
| Author material | 14 | Research groups’ own summaries, citations or software, with journal text still to check |
| Related source | 17 | Separate implementations, clients and corroborating material, with the cited original still to check |
| Pending | 18 | No adequate source could be inspected directly |

The environment permitted access to public source repositories, including the PMLR proceedings, HL7 R4 and W3C release files. It blocked direct requests to external literature services including Crossref and Europe PMC. This is a **partial primary-source review**. No count above certifies a DOI, currency of a linked web page, absence of corrections or retractions, completeness of reporting, or replication of a study. The eight institutional links guide topic selection and remain unchecked. The exercises do not describe local institutional practice.

### Chapter findings and depth added

Each row links to the revised chapter. The final column describes what would still need study beyond the synthetic example.

| Chapter | Finding and revision | Further investigation |
|---|---|---|
| [01 · Decision](manuscript/01.md) | Successful scores excluded unscored people. Reconstruct capture from the whole roster and price fallback reviews. | Estimate the effect of changing the policy in a prospective design. |
| [02 · Records](manuscript/02.md) | Resolve the latest visible revision before testing revisable dates. Separate provider release, ingestion and authority. | Exercise the producer's actual version and replay contract. |
| [03 · Frameworks](manuscript/03.md) | A double sigmoid changes attainable probabilities. Check unreduced losses and a singleton batch. | Evaluate external sites and nested group selection with realistic sample sizes. |
| [04 · Screening](manuscript/04.md) | Calibration is required for interpreting sampled posterior odds. Sampling only some negative screens can inflate sensitivity. | Incorporate finite-population variance, nonresponse and imperfect verification. |
| [05 · Survival](manuscript/05.md) | Work through the cause-specific binary outcome, tie convention, weights and denominator. | Study conditional censoring models, delayed entry and support at late horizons. |
| [06 · Genomics](manuscript/06.md) | Distinguish an unevaluable assay from an absent finding. Derive full-cohort bounds and separate somatic from inherited interpretation. | Validate error rates by assay and indication with qualified specialists. |
| [07 · Single cells](manuscript/07.md) | Donor-level tests precede multiplicity correction. Work a step-up example and compare with SciPy. | Investigate dependence across cell classes and selective reporting in independent donors. |
| [08 · Fusion](manuscript/08.md) | Comparing risk on different subpopulations hid the effect of fallback. Standardize losses by availability pattern. | Quantify drift in conditional risks at a new site. |
| [09 · Images](manuscript/09.md) | Inverse consistency can conceal a geometry error. Verify basis displacements and half-pixel shifts. | Independently review landmark errors for irregular and multiframe acquisitions. |
| [10 · Pathology](manuscript/10.md) | Mixed-resolution coordinates can display the wrong patch. Explain attention selection and test invalid bags. | Validate localization separately from patient classification. |
| [11 · Language](manuscript/11.md) | A valid quotation can contradict a claim. Reconcile support, abstentions and missing evidence. | Test amendment handling and reviewer behavior with blinded adjudication. |
| [12 · Multimodal](manuscript/12.md) | Separate learned scale from fixed temperature. Derive the effect of multiple valid pairs and identify CONCH's training unit. | Audit pretraining overlap, duplicate descriptions and cross-site retrieval. |
| [13 · Discovery](manuscript/13.md) | A top-ranked list can concentrate hits in one family. Match the split and uncertainty unit to the intended claim. | Obtain independent longitudinal evidence with documented label selection. |
| [14 · Development](manuscript/14.md) | Deduplication alone changes the illustrative reporting odds ratio from 2.09 to 1.30. | Compare linkage assumptions and seek independent exposure denominators. |
| [15 · Decision support](manuscript/15.md) | Preserve historical board evidence after amendments. Separate unknown context, no match and valid match. | Validate review and correction workflows under current professional guidance. |
| [16 · Local treatment](manuscript/16.md) | A cell count can misrepresent physical volume. Derive a weighted fraction and preserve spatial information. | Specialist review is required for procedure-specific validation. |
| [17 · Hematology](manuscript/17.md) | Distinguish observed states from continuous histories and any-alert coverage from one-to-one assignment. | Adjudicate episodes and examine how intervention influences onset labels. |
| [18 · Trials](manuscript/18.md) | Separate criterion accuracy from on-time retrieval, referral and enrollment. Work the nested denominators. | Audit missed candidates against the complete dated protocol and site roster. |
| [19 · Supportive care](manuscript/19.md) | Differential response by mode changes a burden estimate from 3.4 to 3.8. Examine a plausible shift to 4.04. | Check measurement equivalence, proxy responses and nonignorable loss. |
| [20 · Visualization](manuscript/20.md) | Explain pointwise Wilson intervals and why group midpoints can distort calibration. | Study clustered uncertainty, comprehension and accessibility with actual users. |
| [21 · AWS](manuscript/21.md) | Reject nested prefixes in the example. Distinguish conditional publication from exactly-once execution. | Test leases, stale writers, immutability, permissions and cleanup in an isolated account. |
| [22 · Azure](manuscript/22.md) | A digest-shaped field and a read-only mount cannot establish provenance or authorization. | Verify artifact identity and test access denial separately from routing. |
| [23 · Google Cloud](manuscript/23.md) | Distinguish inventory arithmetic, dry runs and byte limits. Equivalent counts can hide changed membership. | Validate partition pruning, billing model, region and dated inputs. |
| [24 · Federation](manuscript/24.md) | Reconcile one full gradient step with the original algorithm. Calculate the effect of a missing site. | Examine workload-dependent participation and independently audit privacy accounting. |
| [25 · Monitoring](manuscript/25.md) | Reject invalid ages and mature labels. Compare key multiplicities to catch a duplicate hiding an omission. | Calibrate alerting under dependence and rehearse recovery with the clinical service. |
| [26 · Capstone](manuscript/26.md) | Bound sensitivity to unobserved encounters by policy disagreement group. Distinguish change in capture from change in yield. | Repeat temporal validation and estimate intervention effects in a separate study. |

### Editorial and reproducibility checks

The preface explains evidence labels and the introduction clarifies the observer in the opening case. Chapter-level readings, the bibliography, the source review, and the companion notebooks are linked from the PDF. The institutional and disease examples remain fictional. The journal club asks students to retrieve methods and supplements before interpreting performance. Use the outstanding checks above to select replication assignments.

The [rebuild instructions](README.md#rebuild-and-verify) cover the following checks.

- Run every standalone example and execute all 26 notebooks in clean kernels. Compare generated cells to the committed sources.
- Recompute selected results from every chapter, including the capstone partition, paired bootstrap, tie experiment and shift scenarios.
- Test known failure cases and the revised calculations in [check_review.py](tools/check_review.py). Check that the evidence matrix agrees with every reading number, label and link.
- Render all PDF pages. Check navigation, glyphs, reference targets, notebook paths and figure count. This verifies local structure and rendering. It cannot establish remote availability, clinical validity, accessibility conformance or cloud deployment.

### What remains before a fully verified edition

Start with clinical and regulatory material, including decision support oversight, somatic reporting, toxicity grading, registration guidance, trial reporting and outcome instruments. For each pending, related or author-only item obtain the original dated publication or official standard, resolve the identifier, check updates and record the exact passage. For a quantitative result extract the cohort, test denominator, reference standard, comparator, uncertainty and exclusions. Reassess the wording if any differ. Have independent oncology and methods reviewers examine clinical interpretation and statistical design. No patient data were used and no cloud jobs were submitted.
