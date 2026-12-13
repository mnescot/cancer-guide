# Lab 7: Follow five people

Companion to Chapter 7, *Survival Analysis and Competing Risks*. Synthetic data only. Run the cells in order; later cells reuse names defined in earlier ones.

## Three ways for follow-up to end

Five people are followed from a common origin, such as the day of a transplant. Each row records when follow-up ended and why: relapse (`R`), death without relapse (`D`), or censoring (`C`), which means that observation stopped while the person was still alive and relapse-free. All five enter at time zero. When an event and a censoring share a time, the event is taken to come first.

The function `estimate` walks through the distinct times. At each one it counts the *risk set* (people still under observation and event-free just before that time), adds to the cumulative incidence of relapse and of death, and updates event-free survival. Read each output tuple as: time, size of the risk set, event-free survival, cumulative relapse, cumulative death. The small loops are written to expose the denominators, not for speed; for large cohorts use a tested survival library with sorted risk sets and uncertainty estimates.

{{ example.py }}

By month 4 the estimates are 0.3 event-free, 0.5 relapsed and 0.2 dead without relapse, and they sum to one, which the assertion inside the loop checks at every step. At time two, four people are at risk even though one of them leaves observation at that time.

## Investigate: what if deaths are treated as censoring?

Relabel the death as a censoring and recompute. Before you run the cell, predict whether the final relapse estimate will go up or down, and say where the probability that belonged to death has gone.

{{ explore.py }}

Relapse rises from 0.50 to 0.625. Treating death as censoring is the same as computing one minus a Kaplan-Meier curve for relapse. It pretends that the person who died could still relapse later, and hands their probability to those who remain.

## Extended example: score a predicted relapse risk

Suppose a model predicts a relapse probability of 0.20 for everyone by month 3. The function `contributions` computes each person's contribution to a Brier score for "first relapse by month 3". People whose status at month 3 is known are weighted up by the inverse of the probability of remaining uncensored, to stand in for those who were lost. The example rejects censoring exactly at the horizon and requires that some people remain under observation there.

{{ recipe_brier.py }}

The contributions are 0.04, 0.64, 0, 0.96 and 0.06, and their mean is 0.34. The person who died at month 1 contributes: death before relapse settles the question (no first relapse by month 3), so the outcome is a known zero. The person censored at month 2 contributes nothing directly, and the two people observed after that censoring carry a weight of 1.5. Try a risk of 0.5 and explain why the competing death still contributes.

## Extended example: Kaplan-Meier by hand, with uncertainty

This cell implements the Kaplan-Meier estimator and Greenwood's standard error for a single event type, applies them to the ten-person example of the chapter, and then compares two small groups with a log-rank test.

{{ recipe_km.py }}

Three of ten people were seen to relapse, but the Kaplan-Meier estimate of relapse by month 2 is 0.36, because three people left before month 2 and the remaining five represent them. The standard error of 0.175 is a reminder of how little five people can establish. In the two-arm comparison, five relapses against two give a chi-square of 3.6, just short of the conventional 3.84.

## Extended example: a Cox model from its partial likelihood

The function `fit_cox` maximizes the partial likelihood by Newton's method. At each event time, it compares the covariates of the person who had the event with the weighted average over everyone at risk. The first call fits the four-patient example worked by hand in the chapter. The second fits a simulated trial of 400 people in which treatment truly halves the hazard and a marker raises it.

{{ recipe_cox.py }}

The four-patient hazard ratio is 2.562, the closed-form answer. In the simulated trial the estimated hazard ratios are close to the truth (0.50 for treatment and about 1.82 for the marker), and both confidence intervals contain it. The concordance of about 0.67 says that the model orders two-thirds of usable pairs correctly; it says nothing about whether predicted probabilities are right.

## Extended example: immortal time

Here survival is unrelated to response by construction. Classifying patients by whether they *ever* respond, and counting survival from month 0, makes responders appear to live far longer, because a patient must survive long enough to respond. A landmark analysis classifies by what is known at month 3 and counts from there.

{{ recipe_landmark.py }}

From month 0 the responders' median survival is more than four times the non-responders'. From the landmark the two groups have the same median, which is the truth in this simulation.

## Debrief

Relapse increases from 0.50 to 0.625 when death is treated as censoring. The latter removes death as a competing outcome and redistributes probability to those who remain. Censoring, risk sets and clocks decide what a survival number means; the fitting algorithm is the smaller part of the work.

## Graduate problem

### When a lower rate means more events
Two groups have monthly relapse and competing death hazards (0.03, 0.01) and (0.04, 0.12). Which has greater relapse probability by month twelve? Explain how this can happen even with a lower relapse rate in the first group.

{{ attempt }}

### Worked reasoning
The first probability is 0.75 × (1 - exp(-0.48)), about 0.286. The second is 0.25 × (1 - exp(-1.92)), about 0.213. More people in the first group remain at risk long enough to relapse. The hazard comparison conditions on the evolving risk set. The probability comparison begins with everyone at the common origin.

### Modeling exercise
Modify the lab to return cumulative incidence at each event time with a delayed entry column. Construct a person who enters after the first event. Explain why that person must not contribute to the initial risk set and document your convention at ties.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
