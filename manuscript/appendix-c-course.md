# Using This Book in a Course

This appendix is for instructors and for readers studying independently. It gives the learning outcomes of a one-semester graduate course built on the book, a fourteen-week schedule, a routine for the weekly lab, a semester project, a format for journal club, and a practice examination with solutions and a marking scheme.

## C.1 Audience and learning outcomes

The course suits a mixed class of graduate students in computer science, statistics, biomedical informatics and computational biology, together with clinical fellows and residents. Students should have introductory probability and statistics and be able to read Python. Pair clinical and quantitative students wherever possible: much of the value of the course comes from each seeing the questions the other asks.

By the end of the course a student should be able to:

1. Describe how cancer is diagnosed, staged and treated, and how each kind of oncology data is produced.
2. Frame a clinical question as a specification: population, unit, prediction time, action, comparator, outcome and horizon.
3. Assemble a cohort that respects what was known at the time of prediction, and choose a validation design matched to the independent unit.
4. Evaluate a model's discrimination, calibration and usefulness under capacity limits, with uncertainty.
5. Distinguish an association from the effect of an intervention, and say what evidence each requires.
6. Apply appropriate methods to genomic, imaging, text and multimodal data, and recognize their characteristic failure modes.
7. Design a reproducible, governed computing workflow on a cloud platform, with monitoring and a plan for failure.
8. Defend a decision to proceed with, revise or stop a project, using quantitative and clinical evidence.

## C.2 A fourteen-week schedule

Each week has a reading, a lab from the companion repository, a question for discussion and a short piece of evidence to submit. Chapters marked "skim" are read for orientation; the listed lab is the one done in class.

**Table C.1** A one-semester schedule.

| Week | Reading | Lab | Discussion question | To submit |
|---|---|---|---|---|
| 1 | Introduction, 1, 2 | 2 | What process produced these labels? | Hand calculation of a prediction, a loss and an AUC |
| 2 | 3 | 3 | Which action could change an outcome? | One-page specification with a rival policy |
| 3 | 4, 5 | 4 | What could the system know at scoring time? | Timeline for one patient; a grouped split |
| 4 | 6 | 6 | Who waits for a confirmation that never comes? | Bayes calculation, calibration table, capacity limit |
| 5 | 7 | 7 | How does competing death change absolute risk? | Risk-set table and a horizon-specific estimand |
| 6 | 8, 9; skim 10 | 9 | What is an independent measurement? | Assay coverage audit; donor-level analysis |
| 7 | 11, 12 | 12 | Is the model reading the tissue or the scanner? | A coordinate check and one failure image |
| 8 | 13, 14 | 13 | Which sentence supports this claim? | Retrieval evaluation with an abstention rule; midterm exchange |
| 9 | 15, 16 | 15 | What would turn a ranking into evidence? | Random versus scaffold split; critique of a safety table |
| 10 | 17, 18; skim 19 | 17 | Can an expert detect and correct the error in time? | Evidence packet and reader-study protocol |
| 11 | 20, 21 | 20 | Which patients disappear from the analysis? | Weighted comparison; missing-outcome sensitivity analysis |
| 12 | 22, 23; skim 24, 25 | 23 | Can the display show the wrong release? | Accessible figure with table; release state machine |
| 13 | 26, 27 | 27 | Which failure should stop the service? | Privacy assumptions; incident rehearsal |
| 14 | 28, 29, 30 | 28, 30 | What would justify a prospective study? | Capstone, decision memo and oral defense |

A ten-week quarter can omit Chapters 10, 14, 16, 19, 24 and 25 and combine weeks 12 and 13. A course for clinical trainees can replace weeks 12 and 13 with a longer treatment of Chapters 17, 20 and 22. A course on computational biology can spend three weeks on Chapters 8 to 10 and 15, and treat Chapters 23 to 27 in one.

In the final workshop, submit the Chapter 30 report-to-trial table with the capstone memo. Have a second team challenge one linkage and rerun the sensitivity analysis. The offline lab requires no plugin account or external access.

Chapter 29 can also be introduced early, as a guide to using AI assistants during the course. If students are permitted to use such tools, require them to follow its method: a written specification before any code is generated, the controls of Section 29.4, and a statement of what was verified and how.

## C.3 The weekly lab routine

1. **Predict.** Before running a cell, write down the direction or rough size of the result, the denominator and the comparison.
2. **Run** the notebook from a fresh kernel. Reproduce one printed number by a second route, by hand or with different code.
3. **Change one assumption.** Keep the original run, and explain why the result changes or does not.
4. **Argue the other side.** A partner proposes a competing explanation of the result; together, design a test that would tell the explanations apart.
5. **Record.** Add a dated entry to the project record (Section C.4) saying what follows for the project.

## C.4 The semester project: a research record that survives a handoff

Each team of three or four chooses one synthetic service at the start of term: the morning call list of the running case, a review queue for discordant imaging reports, or a trial referral pathway. All work uses simulated data.

*Week 2: protocol.* A one-page protocol names the population, unit, decision time, action, comparator, outcome, horizon, and one specific finding that would halt the project. This first version is saved before any model is fitted.

*Each block: a dated decision.* At the end of each part of the course the team appends what it learned, what changed, and which earlier conclusion may no longer hold. Unsuccessful runs that shaped the analysis are kept. A model chosen after inspecting twenty variants is reported as the result of that search, with the strongest discarded alternative and the reason for rejecting it.

*Week 8: exchange.* Teams swap records. The receiving team must reconstruct the denominator, reproduce the primary table, trace one example score to the versions of its source data, and propose a plausible second interpretation of the main result. The originating team must either supply a test that discriminates between the interpretations or weaken its claim.

*Week 14: submission.* The final submission contains the protocol history; an executable analysis with its synthetic data generator; one original figure with a table giving the same information; a two-page decision memo; a short incident exercise; and a statement of which team member can defend each result. A reader should be able to tell what was observed, what a model estimated, and what would require evidence from an intervention.

A report that concludes the model should be abandoned can earn full marks. It should give a concrete alternative, such as improving the linkage of outside records, and say which measured limitation that alternative addresses.

## C.5 Journal club as replication

Choose one primary paper for each session: for example the mammography risk model [@MIRAI] for a clinical group, a pathology foundation model [@UNI] for an imaging group, or a trial-matching study [@TRIAL] for an informatics group. Read the methods and supplement before the abstract's headline number.

1. *Reconstruct the study flow* on one page. Count the independent people, measurements and institutions at each stage. Mark every exclusion that needs information unavailable at the proposed time of use. Establish whether pretraining, model selection and external testing draw on overlapping sources.
2. *Translate one claim into a statistic*: numerator, denominator, direction, comparator and unit of uncertainty. If the published data do not allow exact replication, build the smallest synthetic example with the same logical structure and show one way the statistic could change under a shift in selection or measurement. Label it clearly as an illustration.
3. *Assign a defender.* A second reader argues for the original design, and sorts each criticism into one that changes the claim under the authors' stated aim, one that concerns a different use, and one that a clarification would resolve. A fair critique distinguishes limited transportability from a flaw in internal validity.
4. *Propose a replication* that is more than refitting a model to the same public dataset. State what would be held fixed, what varied, and what finding would overturn the original interpretation. Use the TRIPOD+AI checklist for a prediction paper [@TRIPOD] and DECIDE-AI for an early clinical evaluation [@DECIDE].

## C.6 A practice examination

*Allow 90 minutes. Calculators permitted.*

A fictional network has two clinics and one central model. Each clinic contributes 1,000 discharge episodes, and at each the team reviews the 200 highest-scoring episodes.

At clinic A, 100 episodes have a recorded unplanned visit, and 60 of these are among the 200 reviewed. At clinic B, 40 episodes have a recorded visit, and 24 of these are among the 200 reviewed. Both teams note with satisfaction that the model "captures the same share of events at each site".

A later audit of outside hospital records finds 40 additional visits at clinic B that had never been recorded, 8 of them among the reviewed episodes. Nothing changes at clinic A.

**Question 1.** For each clinic compute *capture* (the fraction of events among the reviewed) and *yield* (the fraction of reviews that found an event), before and after the audit.

**Question 2.** Does the conclusion about equal performance at the two sites survive? What can and cannot be inferred from these counts about whether the reviews prevented any visits?

**Question 3.** Outside visits at clinic B are still incompletely captured after the audit. Design an ascertainment study to estimate the true event rate. Say how the analysis code should represent an event whose true date precedes the date it became known.

**Question 4.** The network proposes to pool the 400 review slots across both sites and apply one probability threshold. Explain why the counts above are insufficient to work out the new allocation, and list what further data and checks are needed.

**Question 5.** One night the service publishes revised results for clinic A while clinic B's correction is still being processed. Describe a release procedure that prevents a mixed snapshot, and say what a clinician should see while a run is incomplete.

## C.7 Solutions and marking

**Question 1.** Clinic A: capture $60/100 = 60\%$; yield $60/200 = 30\%$; unchanged by the audit. Clinic B before: capture $24/40 = 60\%$; yield $24/200 = 12\%$. Clinic B after: events $40 + 40 = 80$, of which $24 + 8 = 32$ were reviewed; capture $32/80 = 40\%$; yield $32/200 = 16\%$.

**Question 2.** No. Equal capture was an artifact of incomplete recording at clinic B. Better ascertainment raised measured yield (12% to 16%) and lowered measured capture (60% to 40%), because both numerator and denominator changed: most of the newly found events were among patients who had not been reviewed. The model serves clinic B's patients less well than it appeared, which is the pattern of Section 2.9. Nothing in these counts shows how many visits the reviews prevented. That would need a comparison of outcomes between reviewed and comparable unreviewed patients (Chapters 3 and 20).

**Question 3.** Sample episodes from both the reviewed and the unreviewed groups at clinic B, with known sampling probabilities and without regard to recorded outcome, and determine their true outcomes from an independent source such as a regional claims database or direct contact. Weight by the inverse sampling probabilities to estimate the true event rate and the capture probability in each group. Describe the coverage of the independent source, since a source limited to one insurer introduces its own selection. In code, store for each event both the time it occurred and the time it became available to the system, and build training and evaluation data using only events available at the relevant moment (Chapter 4).

**Question 4.** A common threshold reallocates slots according to how each site's scores are distributed, which summary counts do not reveal. Needed: episode-level scores for both sites, including how ties are broken; evidence that the scores are calibrated at each site, since the same score must mean the same risk for a common threshold to be fair; corrected outcome data for clinic B; the staffing consequences of moving reviews between sites; and the views of patients and staff about the change.

**Question 5.** Write each site's results as immutable, versioned outputs. Validate the complete set against one common data cutoff. Only then switch a single pointer that the display reads, so that the published snapshot changes for all sites at once or not at all (Chapters 23 to 25). While a run is incomplete, the display continues to show the previous complete snapshot, clearly labeled with its date and marked as not current. Test the procedure by injecting a late correction and by retrying a worker mid-run.

**Marking scheme for the project and oral defense (100 points).**

| Component | Points |
|---|---|
| Definition of the target and a defensible cohort | 20 |
| Statistical argument and treatment of uncertainty | 20 |
| Executable implementation and reproducibility | 20 |
| Clinical interpretation, including unequal coverage of patient groups | 15 |
| Design of a safe operating process | 15 |
| Oral defense | 10 |

Score each component independently. Full credit requires that each claim be traceable to evidence, that the analysis survive reproduction by another team, and that at least one meaningful failure case be shown to alter the interpretation. A correct computation with an incomplete target or no sensitivity analysis earns partial credit. A number given without its denominator, an unsupported claim of clinical benefit, or a test result computed on training data earns no credit for that claim. In the oral defense each member answers one question from outside their own discipline; a strong defense names a plausible explanation that competes with the team's preferred one and a feasible way to distinguish them.
