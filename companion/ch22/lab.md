# Lab 22: Draw uncertainty honestly

Companion to Chapter 22, *Visualization for Clinical Review*. Synthetic data only. Run the cells in order.

This lab builds the displays of the chapter with matplotlib. Part 1 draws a five-point calibration plot in a dozen lines, so that nothing about the Wilson interval is hidden inside a library. Part 2 turns that sketch into a reusable review panel and adds ROC and decision curves and a text alternative. Part 3 draws four displays that every oncology reviewer expects to be able to read: a Kaplan-Meier plot with numbers at risk, a swimmer plot, a waterfall plot and an oncoprint.

## Part 1: five groups and their intervals

A risk model has been applied to 265 people, who fall into five groups by predicted risk. The array `p` holds the mean predicted risk in each group, `n` the number of people and `k` the number who had the event. The observed proportion is `f = k / n`.

The next three lines are the Wilson score interval of Section 22.3, written out. `mid` is the center of the interval, which is pulled from `f` toward one half, and `half` is its half-width. Because the interval is not centered on the observed proportion, the error bar above the point and the error bar below it have different lengths: `mid + half - f` upward and `f - mid + half` downward. These are intervals for independent binary outcomes within fixed groups. Repeated encounters by the same patient would call for a clustered analysis, such as a bootstrap that resamples patients.

{{ example.py }}

The widths grow from 0.13 in the group of 100 to 0.50 in the group of 10. The last point sits at a predicted risk of 0.9 with an observed proportion of 0.7, and its interval runs from about 0.40 to 0.89. The figure object exists but has not been shown yet; the cell after the next one displays it.

## Investigate

Hold the fraction in the last group at 70% and increase its size tenfold. Recompute the interval. What limitation of the model remains visible?

{{ explore.py }}

The first two lines render the figure to SVG in memory, which is how a web service would produce it without touching a disk. With 100 people instead of 10 the width shrinks to 0.18. The next cell displays the SVG.

{{ show.py }}

## Part 2: a review panel for a risk model

The functions in this file are the ones that draw Figure 22.3 in the book. `wilson` is the interval again, as a function. `calibration_table` bins 3,000 synthetic predictions and records, for each bin, both the nominal midpoint and the mean forecast of the people in it. `calibration_panel` stacks three panels on one probability axis: observed frequency with intervals and printed sample sizes, the distribution of predictions, and the number of people at or above each candidate threshold. `roc_and_decision` draws the ROC curve with the operating point marked and a decision curve beside it. `text_alternative` writes the sentence that a screen-reader user, or a reader in a hurry, should receive in place of the picture.

Read the comments as you go: each plotting call is annotated with the design decision it implements.

{{ recipe_model_review.py }}

Four things to check in the output. The Wilson interval for 7 of 10 is 0.397 to 0.892, matching the hand calculation. The normal-approximation ("Wald") interval for 10 of 10 collapses to a single point, which is the failure that motivates Wilson. The highest occupied bin holds only 14 people, and its mean forecast (0.73) is below the nominal midpoint (0.75); the bins above it are empty and correctly produce no point. And the pooled calibration error for the two follow-up routes is exactly zero while each route alone is off by ten percentage points, in opposite directions.

## Part 3: displays for cohorts and patients

`kaplan_meier` computes the survival estimate from first principles (Chapter 7) and `survival_plot` draws it as a step function, with a tick at every censoring time and a table of numbers at risk aligned under the time axis. `swimmer_plot` draws one horizontal bar per patient for time on treatment, with markers for first response and progression and an arrow for treatment that is continuing. `waterfall_plot` sorts patients by their best percentage change in tumor size. `oncoprint` draws a genes-by-tumors matrix in which a gene that was *not tested* is drawn differently from one that was tested and found unaltered, and reports the altered fraction among tumors tested.

{{ recipe_patient_displays.py }}

The printed lines give the numbers a reader should be able to recover from the pictures. At 12 months, 18 people remain at risk in the standard arm and 30 in the experimental arm; by 24 months only 2 and 5 remain, so the right-hand tails of the curves rest on very few people. In the oncoprint, *ERBB2* is amplified in 5 of the 20 tumors that were tested for it (25%). Dividing by all 30 tumors would give 17%, silently counting ten untested tumors as negative.

## Debrief

The interval width contracts to about 0.18 while the observed rate remains 0.20 below the prediction. Precision and calibration answer different questions. More data made us more certain that the model overstates risk in its top group; it did not make the model better.

Across the three parts the same habits recur. Show the count behind every estimate as a number, not as marker size. Put points where the data are (the mean forecast, the censoring time), not where the grid is. Never let color carry a distinction alone. And write the sentence that states the comparison, because some readers will receive only the sentence.

## Graduate problem

### Recover the hidden stratum
A published chart reports 44 events among 200 people. A filtered view for one service reports 42 among 190. Compute the complementary count and rate. Then assess what could safely be concluded about a difference between services.

{{ attempt }}

### Worked reasoning
The complement has two events among ten people, or 20%. The larger group has about 22.1%. The difference is too imprecise to support a claim of equivalence. The complementary count is recoverable even if its own row is hidden. This is both a disclosure problem and a statistical presentation problem.

### Visualization exercise
Modify the calibration notebook to display the two follow-up routes from this chapter individually and pooled. Add interval bars and a text alternative describing the reversal. Explain what extra information is needed before attributing the difference to model bias.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
