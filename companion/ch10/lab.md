# Lab 10: Make abstentions measurable

Companion to Chapter 10, *Multi-Omics Integration*. Synthetic data only. Run the cells in order.

Two imaginary risk models, one per assay, have each produced a probability for four patients. The array `scores` has one row per patient and one column per model; `NaN` marks a patient for whom that assay, and so that model's prediction, is unavailable. The first patient has both scores, the second and third have one each, and the fourth has neither.

The function `combine` is the simplest possible late fusion: an equal-weight average of whichever predictions exist. It is an inexpensive benchmark with three properties worth noticing. It refuses inputs that are not probabilities. It assumes the two models predict the same outcome over the same time window in the same population. And when a patient has no prediction at all it returns `NaN`, an explicit abstention, where a careless implementation would return zero or silently drop the row.

{{ example.py }}

Three of four patients receive a score, so coverage is 0.75. A dashboard that silently removed the fourth patient would show only the cases that survived the pipeline; the denominator of eligible people has to be kept independently of the scores.

## Investigate

Simulate loss of the second instrument. Count newly excluded people and changes among people who still have scores.

{{ explore.py }}

One additional person loses coverage. The first patient is still scored, but the score falls from 0.2 to 0.1 because it now rests on one model instead of two. An outage therefore changes the predictions of people who remain covered as well as removing others, and nothing guarantees that an average of two calibrated models, or what is left of it, is itself calibrated.

## Extended example: a classifier that learns the instrument

A proteomic study measures 40 proteins in 400 samples over two instrument runs. Each run shifts every protein by its own offset. In the *confounded* design every relapse sample was processed in the second run; in the *balanced* design each run holds half of each group. The code reports how well the data predict the run, how well they predict relapse, and how well they predict relapse after each run's mean has been subtracted (with the means estimated inside each training fold).

{{ recipe_batch.py }}

In the confounded design the classifier is perfect even when the simulation contains no biology at all, and after centering it is at chance whether or not biology is present: once run and outcome coincide, no arithmetic on these data can tell them apart. In the balanced design the batch effect is just as large (the run is still perfectly predictable), yet the relapse classifier is at chance without biology and well above it with biology, before and after correction. The remedy was applied when the samples were assigned to runs.

## Extended example: a leakage-aware stack

Two synthetic matrices, `rna` and `protein`, have one row per donor, and each carries an independent piece of the signal. A logistic model is fitted to each block on the first 200 donors. The stacking model is trained only on out-of-fold predictions from those donors, and the last 100 donors are used once, for the final evaluation.

{{ recipe_stack.py }}

The two single-block ROC areas are 0.732 and 0.773 and the stack reaches 0.835. The gain exists because the two blocks were built to carry complementary signal and every donor has both; correlated views would add much less.

## Extended example: three fusion strategies on the same donors

Now a larger simulation with a known structure: one hidden factor is visible to both assays, one only to RNA (400 features) and one only to protein (30 features), and all three affect the outcome. Single-assay models, early fusion (concatenate the features), intermediate fusion (reduce the concatenated features to a few factors first) and late fusion (stack the single-assay scores) are fitted on 1,000 donors and compared on the same 500 held-out donors. A paired bootstrap over donors gives an interval for the gain of late fusion over the best single assay, and the final table shows how much of each assay's variance each joint factor explains.

{{ recipe_fusion.py }}

Every fusion beats either assay alone here, intermediate fusion most of all, because the simulation was built from factors. The paired interval for the late-fusion gain excludes zero. In the last table the first factor explains RNA only, the second both assays, the third protein only: the shared and private structure of Section 10.5 recovered from data.

## Debrief

One additional person loses coverage when the second instrument fails, and the first prediction falls from 0.2 to 0.1: even survivors of the outage can have changed calibration. More generally, each cell showed a number that looks like model performance and depends on something else: who was scorable, which run a sample was in, whether the stack saw its own training data, and whether two models were compared on the same people.

## Graduate problem

### Find the minimum-error mixture
Suppose two unbiased prediction errors have variances 0.04 and 0.09 and covariance 0.01. Derive the weight w on the first prediction that minimizes mean squared error for weights summing to one. Compare the resulting loss to the simple average.

{{ attempt }}

### Worked reasoning
Expand the loss as 0.04w² + 0.09(1-w)² + 0.02w(1-w). Its derivative is 0.22w - 0.16, giving w = 8/11. The minimum is approximately 0.0318. Equal weights give 0.0375. Estimating three moments from a small validation sample introduces uncertainty that the exact calculation ignores.

### Design exercise
Repeat the analysis when view availability depends on symptom severity. Identify the assumptions required to estimate a common target population's error and explain what happens if one severity stratum never receives the second assay.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
