# Graduate course in AI for cancer research and clinical care

[Textbook](AI-for-Cancer-Research-and-Clinical-Care.pdf) · [Lab installation and chapter directory](README.md) · [Project, examination and suggested solutions](manuscript/course.md)

For journal club, start with the [source review](REFERENCES.md). Distinguish papers from software and author summaries. Choose one outstanding question from the [chapter review](REVIEW.md) and locate the original methods or standard before presenting a conclusion.

## Learning outcomes

By the end of the course, students should be able to reconstruct a time-valid oncology cohort, justify an independent unit of evaluation, derive a relevant loss or probability model, distinguish an association from an intervention effect, design a reproducible computing workflow, and defend a go, revise or stop decision using quantitative and clinical evidence.

Use a 14-week seminar with a computational workshop. Students should have introductory regression, probability, linear algebra and Python experience. Pair clinicians with quantitative or engineering students where possible. Use the supplied synthetic data throughout. No clinical records or cloud accounts are required.

## Suggested schedule

| Week | Chapters and lab | Question for discussion | Evidence to submit |
|---|---|---|---|
| 1 | Introduction and [1](companion/ch01/lab.ipynb) | Which action could change an outcome? | Decision contract and rival policy |
| 2 | [2](companion/ch02/lab.ipynb) and [3](companion/ch03/lab.ipynb) | What could the system know at scoring time? | Actor-specific timeline, grouped split and negative control |
| 3 | [4](companion/ch04/lab.ipynb) | Who will have to wait for confirmation? | Bayes calculation, calibration plot and capacity constraint |
| 4 | [5](companion/ch05/lab.ipynb) | How does competing death change absolute risk? | Risk-set table and horizon-specific estimand |
| 5 | [6](companion/ch06/lab.ipynb) and [7](companion/ch07/lab.ipynb) | What is an independent measurement? | Assay coverage audit and donor-level precision calculation |
| 6 | [8](companion/ch08/lab.ipynb) and [9](companion/ch09/lab.ipynb) | Which error does another modality resolve? | Ablation results, coordinate test and a failure image |
| 7 | [10](companion/ch10/lab.ipynb) to [12](companion/ch12/lab.ipynb) | Is the model reading the right tissue or passage? | Journal club, retrieval controls and midterm reproduction by another team |
| 8 | [13](companion/ch13/lab.ipynb) and [14](companion/ch14/lab.ipynb) | What would turn a ranking into credible evidence? | Time-stamped benchmark design and safety table critique |
| 9 | [15](companion/ch15/lab.ipynb) to [17](companion/ch17/lab.ipynb) | Can an expert detect and correct an error in time? | Evidence packet and reader or alert evaluation protocol |
| 10 | [18](companion/ch18/lab.ipynb) and [19](companion/ch19/lab.ipynb) | Which population disappears from analysis? | Standardized comparison and missing-outcome sensitivity analysis |
| 11 | [20](companion/ch20/lab.ipynb) and [21](companion/ch21/lab.ipynb) | Can a dashboard present the wrong release? | Accessible display, interpretation test and release state machine |
| 12 | [22](companion/ch22/lab.ipynb) to [24](companion/ch24/lab.ipynb) | What changes when an analysis moves or stays local? | Cross-provider fixture, authorization matrix and privacy assumptions |
| 13 | [25](companion/ch25/lab.ipynb) | Which failure warrants stopping the service? | Incident rehearsal, independent denominator and restart evidence |
| 14 | [26](companion/ch26/lab.ipynb) | What evidence would justify a prospective study? | Executable capstone, two-page decision memo and oral defense |

## Workshop routine

1. Predict a direction or a numerical result before opening the solution. State the denominator and the comparison.
2. Run the notebook from a fresh kernel. Reconstruct one output with a second calculation.
3. Change one assumption. Preserve the original run and explain why the new result changes or stays fixed.
4. Ask another student to defend a competing explanation. Propose a discriminating test.
5. Add a dated entry to the research record describing the consequences for the proposed service or study.

## Assessment

The 100-point rubric in the book allocates 20 points each for cohort design, statistical reasoning and executable reproduction, 15 each for clinical interpretation and operations, and 10 for the defense. Each team submits its protocol history, analysis, annotated figure with a table equivalent, decision memo and incident exercise. The independent examination and its solutions are public practice material. For graded use, vary the site mix, outcome ascertainment and capacity before assigning the exercise.

A reproducible negative result can receive full credit. Evaluate whether the conclusion follows from the evidence, whether assumptions are inspectable and whether the proposed next study could resolve an important uncertainty.
