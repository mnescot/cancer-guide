# Graduate course in AI for cancer research and clinical care

[Textbook (PDF)](AI-for-Cancer-Research-and-Clinical-Care.pdf) · [Lab installation and chapter directory](README.md) · [Full course guide: project, journal club, examination and solutions](manuscript/appendix-c-course.md)

This page is the short syllabus. Appendix C of the book has the full guide.

## Learning outcomes

By the end of the course, students should be able to describe how oncology data are produced; frame a clinical question as a buildable specification; assemble a time-valid cohort and choose a validation design that matches the independent unit; evaluate discrimination, calibration and usefulness under capacity limits; distinguish an association from the effect of an intervention; apply and critique methods for genomic, imaging, text and multimodal data; design a reproducible, governed workflow on a cloud platform; and defend a decision to proceed, revise or stop.

Students need introductory probability and statistics and the ability to read Python. Chapter 1 supplies the oncology, Chapter 2 the machine learning and Appendix A the mathematics. Pair clinical and quantitative students where possible. All labs use synthetic data; no clinical records, GPU or cloud account is required.

## Fourteen-week schedule

| Week | Reading | Lab | Question for discussion | Evidence to submit |
|---|---|---|---|---|
| 1 | Introduction, 1, 2 | [2](companion/ch02/lab.ipynb) | What process produced these labels? | Hand calculation of a prediction, a loss and an AUC |
| 2 | 3 | [3](companion/ch03/lab.ipynb) | Which action could change an outcome? | One-page specification with a rival policy |
| 3 | 4, 5 | [4](companion/ch04/lab.ipynb) | What could the system know at scoring time? | Timeline for one patient; a grouped split |
| 4 | 6 | [6](companion/ch06/lab.ipynb) | Who waits for a confirmation that never comes? | Bayes calculation, calibration table, capacity limit |
| 5 | 7 | [7](companion/ch07/lab.ipynb) | How does competing death change absolute risk? | Risk-set table and a horizon-specific estimand |
| 6 | 8, 9; skim 10 | [9](companion/ch09/lab.ipynb) | What is an independent measurement? | Assay coverage audit; donor-level analysis |
| 7 | 11, 12 | [12](companion/ch12/lab.ipynb) | Is the model reading the tissue or the scanner? | A coordinate check and one failure image |
| 8 | 13, 14 | [13](companion/ch13/lab.ipynb) | Which sentence supports this claim? | Retrieval evaluation with an abstention rule; midterm exchange |
| 9 | 15, 16 | [15](companion/ch15/lab.ipynb) | What would turn a ranking into evidence? | Random versus scaffold split; critique of a safety table |
| 10 | 17, 18; skim 19 | [17](companion/ch17/lab.ipynb) | Can an expert detect and correct the error in time? | Evidence packet and reader-study protocol |
| 11 | 20, 21 | [20](companion/ch20/lab.ipynb) | Which patients disappear from the analysis? | Weighted comparison; missing-outcome sensitivity analysis |
| 12 | 22, 23; skim 24, 25 | [23](companion/ch23/lab.ipynb) | Can the display show the wrong release? | Accessible figure with table; release state machine |
| 13 | 26, 27 | [27](companion/ch27/lab.ipynb) | Which failure should stop the service? | Privacy assumptions; incident rehearsal |
| 14 | 28, 29, 30 | [28](companion/ch28/lab.ipynb), [30](companion/ch30/lab.ipynb) | What would justify a prospective study? | Capstone, decision memo and oral defense |

In the final workshop, submit the Chapter 30 report-to-trial table with the capstone memo. Have a second team challenge one linkage and rerun the sensitivity analysis. The offline lab requires no plugin account or external access.

Chapter 29 (using an AI research workbench) can also be assigned in week 1 as the course policy on AI assistants: a written specification before code is generated, the controls of its Section 29.4, and a statement of what was verified.

## Workshop routine

1. Predict a direction or number before running a cell. State the denominator and the comparison.
2. Run the notebook from a fresh kernel. Reproduce one output by a second route.
3. Change one assumption. Keep the original run and explain the difference.
4. Have a partner defend a competing explanation. Design a test that discriminates.
5. Add a dated entry to the project record.

## Assessment

The 100-point scheme in Appendix C allocates 20 points each to cohort design, statistical reasoning and executable reproduction, 15 each to clinical interpretation and operating process, and 10 to the oral defense. A reproducible negative result can earn full credit. Every chapter ends with exercises; solutions to a selection are collected at the back of the book.
