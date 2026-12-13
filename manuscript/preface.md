# Preface

Cancer care produces more data per patient than almost any other part of medicine: sequenced tumor genomes, gigapixel pathology slides, serial scans, years of laboratory values, thousands of pages of notes. Machine learning has become very good at finding patterns in exactly these kinds of data. It is natural to expect the combination to transform oncology, and in specific, well-studied places it has begun to. Yet most models that perform impressively in a publication are never used, and some that are used do not help. The gap between a good model and a useful one is the subject of this book.

That gap is rarely a matter of algorithms. It opens when a model is trained on information that would not have been available at the moment of decision; when the outcome it learned was a record of who was tested and not of who was ill; when it ranks patients accurately and no one has the capacity to act on the ranking; when it works at the hospital that built it and nowhere else. Closing the gap takes knowledge that is usually held by different people: clinicians who know what a decision involves, statisticians who know what a comparison can show, and engineers who know how to make a system behave the same way twice. This book is written for all three, and its aim is to give each enough of the others' knowledge to work on the same problem.

## Who this book is for

We have four kinds of reader in mind.

*Developers and data scientists* who can build and train models and are new to oncology. For you, Chapter 1 explains the disease, its treatment and its data, and each later chapter begins with how a measurement is made before turning to how it is modeled.

*Computational researchers* in genomics, imaging or drug discovery who want a connected view of methods across the field and of the path from a research result to clinical use.

*Clinical analysts and informaticians* who work with health records and registries and want a rigorous treatment of validation, causal questions and operations.

*Clinicians* who are asked to evaluate, adopt or help design AI systems. For you, Chapter 2 builds machine learning from first principles, and the mathematics throughout is introduced with worked numerical examples before it is used.

The book is designed to support a one-semester graduate course, and Appendix C gives a syllabus, assessment plan and project.

## What you need to know

We assume that you can read Python, and that you have met probability and basic statistics at the level of an introductory course: conditional probability, means and variances, the idea of a confidence interval. Some linear algebra (vectors, matrices and their products) and a little calculus (what a derivative is) are needed for the mathematical passages. Appendix A reviews all of this and fixes the notation used in the book. No prior knowledge of cancer biology or clinical medicine is assumed, and none of machine learning beyond what Chapter 2 supplies.

## How the book is organized

The thirty chapters fall into nine parts.

**Part I, Foundations** (Chapters 1 to 5), supplies the shared vocabulary: cancer and its care, machine learning, the framing of a clinical question, clinical data and time, and the software frameworks and validation methods used in every later chapter. Read these in order.

**Part II, Risk, Screening and Time** (Chapters 6 and 7), covers the two statistical settings that dominate oncology: rare events and events that unfold over years.

**Part III, Molecular and Imaging Data** (Chapters 8 to 12), moves from the tumor genome through single-cell and multi-omic measurements to radiology and pathology images.

**Part IV, Language and Multimodal Models** (Chapters 13 and 14), covers large language models for clinical text and models that learn jointly from images and language.

**Part V, Therapeutic Discovery and Development** (Chapters 15 and 16), follows a medicine from target identification to post-marketing safety surveillance.

**Part VI, AI in Clinical Practice** (Chapters 17 to 22), takes up decision support, surgery and radiation, blood cancers and cellular therapy, clinical trials and causal evidence, survivorship, and visualization.

**Part VII, Cloud Platforms, Privacy and Operations** (Chapters 23 to 27), builds one governed workload on AWS, Azure and Google Cloud, then turns to privacy, federated learning, and the monitoring and governance of deployed systems.

**Part VIII, Capstone** (Chapter 28), carries a single project from question to decision memo.

**Part IX, Working with an AI Research Workbench** (Chapters 29 and 30), examines how to specify and verify work delegated to an AI assistant. We use Claude Science to study the review process, then Codex and the Life Science Research plugin to trace an evidence search into a reproducible analysis.

After Part I, the parts are largely independent, and the Introduction suggests routes through the book for different readers. Within a chapter, sections build on one another and should be read in sequence.

## How each chapter works

Every chapter has the same anatomy. It opens with a concrete situation and a list of **learning objectives**. Numbered sections then develop the ideas, each new term set in **bold** where it is defined. **Worked examples** carry out calculations by hand with small numbers, so that every formula is seen in use before it appears in code. Shaded boxes mark a *key idea*, a *common pitfall*, a *practice tip*, a *note*, or a *clinical caution*. A section on **emerging directions** surveys what is changing, and a **hands-on lab** walks through complete, runnable code. The chapter closes with a **summary**, a list of **key terms** (collected in the Glossary), **exercises** that range from calculations to design problems, **solutions** to a selection of them (collected at the back of the book), and annotated **further reading**.

Many chapters return to one fictional institution, Wexcombe Cancer Center, and to one deliberately ordinary problem: a small team that can make only a few follow-up telephone calls each morning and wants to make the ones that matter. The Introduction presents the case. We chose it because it is simple enough to hold in mind and rich enough that every theme in the book, from label quality to cloud architecture, turns out to bear on it.

## The companion repository

All code in the book is in the companion repository, <https://github.com/mnescot/cancer-guide>, organized by chapter under `companion/`. Each chapter directory contains the listings as Python files, a Jupyter notebook (`lab.ipynb`) that runs them in order with commentary and a graduate problem, and the Markdown from which the notebook is generated. The listings in the book are copied from these files by the build, so what you read is what runs.

The labs use small synthetic datasets generated in the code. They require no patient data, no cloud account, no graphics processor and no network access, and each runs in seconds on a laptop. That is a deliberate constraint. It means that the labs demonstrate *methods and their failure modes*, with known ground truth, and not the performance of any model on real patients. Where a chapter discusses a large pretrained model or a cloud service, the lab reproduces its essential logic in miniature and the text says what would differ at scale. Appendix B explains how to set up the environment, lists the tested versions, and describes how the book itself is built from source.

## Conventions

`Monospaced type` is used for code, file names and the names of functions and parameters. Mathematical notation is summarized in Appendix A. Displayed equations are numbered within chapters, as are figures, tables, listings and worked examples. Citations appear as numbers in square brackets and refer to the References at the back. Cross-references in the PDF are links.

## The scope of the book and the eight reference centers

To decide what a comprehensive book on this subject should cover, we used as a reference the range of clinical care and research pursued at eight leading cancer centers in the United States: MD Anderson Cancer Center, Memorial Sloan Kettering Cancer Center, Mayo Clinic, Fred Hutchinson Cancer Center, the Johns Hopkins Kimmel Cancer Center, Cleveland Clinic, Dana-Farber Cancer Institute and UPMC Hillman Cancer Center. Between them they span prevention and screening, molecular diagnostics, every treatment modality, cellular therapy and transplantation, pediatric and rare cancers, population science, and care delivered across community networks. Appendix D maps those areas, and the major disease sites, to the chapters of this book. The centers define our scope only. The examples in the book are constructed for teaching; none describes the systems, data or practice of any real institution, and no endorsement by or affiliation with any of them is implied.

## What changed in this edition

This edition is a thorough restructuring. Earlier editions presented each topic as a compact essay that assumed much of the background it needed. In this edition:

- Two new opening chapters provide the oncology and the machine learning on which everything else depends, and an appendix reviews the mathematics.
- Every chapter has been rewritten as continuous, sectioned exposition in which concepts are defined before they are used, with learning objectives, worked examples, a summary, key terms and graded exercises.
- The chapters on frameworks and libraries and on the three cloud platforms have been expanded substantially.
- Chapters are grouped into parts with explicit transitions between them, and material formerly scattered across supplementary sections has been integrated into the chapters where it belongs.
- Two closing chapters cover Claude Science, Codex and the Life Science Research plugin. Both labs run without an account or a network connection.
- The book is typeset by a new open pipeline, with numbered figures, tables, listings and equations, a glossary and an index.

## A caution, stated plainly

This book was drafted and revised with the assistance of AI systems and has not undergone independent clinical peer review. It is a textbook, not a clinical protocol. Nothing in it is medical advice, and none of its code is suitable for use in patient care. The repository file `REFERENCES.md` records which cited sources were checked against the original during editing and which remain to be verified; treat every factual claim about a product, regulation, guideline or published result as a pointer to the primary source, which you should read before relying on it. Cloud services and regulations in particular change faster than books. Any use of these methods with real patient data requires the review of your institution's clinical, statistical, privacy, security and regulatory authorities.

We would be glad to hear of errors. Please open an issue in the companion repository.
