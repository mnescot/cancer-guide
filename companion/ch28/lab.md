# Lab 28: Train behind a temporal boundary

Companion to Chapter 28, *Capstone: The Morning Review Queue*. Synthetic data only. Run the cells in order; later cells reuse the variables of earlier ones.

This notebook is the whole capstone project in seven cells. It simulates 180 mornings of twelve discharges, fits a model on the first 111, and evaluates a three-slot review queue on the last 60. Each cell answers one question from the project brief in Section 28.1 of the chapter. Before you run a cell, read the paragraph above it and write down what you expect to see.

## Step 1: simulate the service and fit the model

The expression for `logit` is the synthetic data generator, the "truth" of this small world. It depends on a prior-utilization count `use`, a latent symptom burden `latent`, and a shift of 0.6 in log odds for the later period. The pipeline sees only the two columns of `X`: the count, and the symptom score with some values hidden (10% early, 35% late). The model is fitted on days 0 to 110 and scored on days 120 to 179; the assertion checks that more than nine days separate the two.

The random seed fixes one simulated population. The period shift is invisible to training, so check the mean forecast against the mean outcome before interpreting any absolute probability.

{{ example.py }}

The Brier score on the evaluation period is 0.154. On its own this number means little; the next cell supplies the comparisons.

## Step 2: evaluate a constrained queue

`evaluate` reshapes the 720 evaluation scores into 60 mornings of 12 and selects the top `slots` each morning. `compare` runs the candidate and the baseline (prior utilization, ties broken by arrival order), takes the per-morning difference in events covered, and bootstraps the 60 differences. Compare candidate and baseline at three slots, then at twelve. Which metrics must coincide at full capacity, even if calibration is poor?

{{ explore.py }}

At three slots the candidate captures 0.5028 of events (91 of 181) against 0.3425 (62 of 181) for the baseline, with a yield of 0.5056 and a paired difference of 0.4833 events per morning (95% bootstrap interval 0.2833 to 0.6833). At twelve slots everyone is reviewed, so capture is 1 for both and the difference is exactly zero. The last lines show that the model under-forecasts: mean prediction 0.177 against an observed rate of 0.251, and a constant-prevalence Brier score of 0.194 for reference.

## Step 3: who is inside and outside the queue?

This cell audits selection, coverage and forecast error separately for episodes with a missing and a present symptom score.

{{ recipe_audit.py }}

Of 239 episodes missing a score, 68 were reviewed and 21 of their 56 events were covered (37.5%). Of 481 with a score, 112 were reviewed and 70 of 125 events were covered (56%). The missing group receives a larger share of reviews per person and still has lower event capture.

## Step 4: calibration and a cautious update

The cell tabulates forecast against outcome by quartile of forecast, then estimates a single constant to add to the log odds using only days 120 to 149 and tests it on days 150 to 179.

{{ recipe_calibration.py }}

Every quartile is under-forecast. The estimated shift is 0.545 (the generator's true shift is 0.6). On the held-out half, the mean forecast moves from 0.173 to 0.245 against an observed 0.247, and the Brier score improves from 0.1479 to 0.1409. The queues do not change at all, because adding a constant to every log odds preserves order.

## Step 5: the four groups and the tie rule

`queue` rebuilds each list with an explicit tie-breaker, `partition` assigns every episode to one of four groups, and the loop repeats the comparison under 2,000 shared random tie orders. The final lines ask how many unrecorded events among the baseline-only selections would erase the difference.

{{ recipe_policy.py }}

Both lists select 95 episodes (40 events); the candidate alone selects 85 (51 events); the baseline alone selects 85 (22 events); neither selects 455 (68 events). The difference is 51 − 22 = 29. Under random tie orders the 5th, 50th and 95th percentiles of the difference are 22, 26 and 31. There are 63 apparent negatives among the baseline-only selections, and 29 of them would have to be unrecorded events to produce a tie.

## Step 6: separate outcome drift from missingness

The cell generates 12,000 fresh episodes and evaluates the fitted model under four scenarios: missingness 10% or 35%, crossed with a log-odds shift of 0 or 0.6. The same random draws are used in every scenario.

{{ recipe_shift.py }}

The outcome shift leaves the mean prediction unchanged (0.1673) while mean risk rises from 0.1825 to 0.2575. More missingness, at the later outcome mechanism, lowers expected yield from 0.5498 to 0.4997 and raises expected Brier loss from 0.1541 to 0.1632, even though the mean prediction moves closer to mean risk.

## Step 7: rehearse the monitoring plan

The last cell divides the evaluation period into six blocks of ten mornings and applies two three-standard-deviation limits derived from the development period: one to the fraction of missing symptom scores (an input, visible immediately) and one to the event rate (an outcome, visible nine days after the block ends).

{{ recipe_monitor.py }}

The input monitor fires in every block and is available on day 129. The outcome monitor fires in the first and third blocks only and is first available on day 138. Missingness was detectable at once; the rise in event rate was both later and less reliably detected.

## Debrief

At twelve slots both policies capture every event and have yield equal to prevalence. At three, the candidate covers about 0.48 extra recorded events per day. Average predicted risk remains too low. Every number in this notebook describes recorded events covered by a list in a simulated population. None of them is an estimate of events prevented.

## Graduate problem

### Which observation would change the decision?
Of 181 events, 56 occur in the group missing symptoms. The model covers 21 of those and 70 of the remaining 125. Compute the two capture rates and the change in total capture if eight more missing-group events were covered at the cost of losing five measured-group events. Hold capacity fixed.

{{ attempt }}

### Worked reasoning
Capture is 37.5% with missing symptoms and 56% with measured symptoms. The proposed exchange raises these counts to 29 and 65, giving approximately 51.8% and 52%. Total capture becomes 94/181, about 51.9%, up from 50.3%. This is an arithmetic possibility conditional on hindsight. It supplies no implementable policy for finding those eight people prospectively.

### Oral defense
Choose one finding that would halt the project and one that would justify a further study. Present the affected population, evidence source, expected direction of bias and a design capable of distinguishing your explanation from a credible alternative.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
