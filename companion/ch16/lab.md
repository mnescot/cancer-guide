# Lab 16: Estimands and a reporting signal

Companion to Chapter 16, *Drug Development and Safety Surveillance*. All data are
synthetic, the code uses only the Python standard library, and nothing here is a
real drug or a real safety finding. Run the cells in order.

The lab makes two of the chapter's calculations concrete: how a reporting odds
ratio responds to duplicate reports, and how an intercurrent event such as early
discontinuation changes which estimand a trial reports.

## A reporting odds ratio and its interval

The core demonstration computes the reporting odds ratio and its approximate 95%
Wald interval, on the log scale and transformed back to the odds scale, from the
four cell counts of the chapter's worked example. The interval's width describes
sampling variation under the model's assumptions; it cannot capture selective
reporting or undetected duplication. The function refuses a table with a zero or
negative cell, because the ratio would divide by zero and the log standard error
would be undefined. Note that the second column of the table counts reports
*without* the event, and that no cell counts all the people exposed to a product.

{{ example.py }}

The output is `(0.89, 2.09, 4.88)`: a point estimate of 2.09 flanked by an
interval that includes 1, so even at face value this is a weak signal.

## Investigate

Double only the focal event count to imitate a batch of duplicate follow-ups. How
do the point estimate and the apparent precision respond?

{{ explore.py }}

Duplicates roughly double the estimated ratio and *reduce* the nominal log
standard error, the deceptive combination: a larger, apparently more precise
signal built from dependent reports that add no independent evidence.

## Intercurrent events and the estimand

This recipe reproduces the chapter's discontinuation example. The same trial
counts yield three different results depending on how the intercurrent event of
early discontinuation is handled: a complete-case analysis using only evaluable
patients, a composite estimand that counts discontinuation as failure, and the
bounds on a treatment-policy estimand when post-discontinuation outcomes are
simply missing.

{{ recipe_estimand.py }}

The complete-case view favors the new strategy (50.0% against 45.3%); the
composite view reverses it (40% against 43%); and the treatment-policy bounds
overlap so heavily that the honest conclusion is that the trial needs better
follow-up, not a cleverer imputation. Nothing about the patients changed between
the three views; only the rule for the intercurrent event did.

## Prognostic is not predictive

This recipe reproduces the marker example. It computes the between-arm benefit at
each marker level, their difference (the interaction), and the standard error of
that difference from binomial cell variances.

{{ recipe_interaction.py }}

The marker-positive group has the higher treated response but the smaller
benefit; the interaction is -0.10 with a squared standard error of exactly
0.00865, giving a 95% interval from about -0.28 to 0.08. The interval straddles
zero, so the example cannot by itself establish that the marker modifies the
drug's effect. A model trained to find responders on the new arm alone would pick
the group that gains the least.

## Graduate problem

### How much interaction information is available?
Assume 100 independent participants per cell in the marker example. Using
binomial variances, estimate the standard error for the interaction and give an
approximate 95% interval. Explain why subgroup point estimates alone can be
misleading.

{{ attempt }}

### Worked reasoning
Add the four terms p(1-p)/100. Their sum is 0.00865, giving a standard error of
about 0.093. A normal approximation gives -0.10 plus or minus 0.182, or roughly
-0.282 to 0.082. Both substantial heterogeneity and no interaction remain
compatible with the example. The calculation assumes fixed strata and no search
over cutoffs.

### Trial design exercise
Rewrite the discontinuation example as two explicit estimands. For each, specify
what must be collected after discontinuation and which missing-outcome
assumptions would need a sensitivity analysis.

**Your response**  
State your assumptions and identify one observation that would change your
conclusion.
