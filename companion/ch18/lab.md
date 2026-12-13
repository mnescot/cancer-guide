# Lab 18: Lose location in a histogram

Companion to Chapter 18, *Surgery and Radiation Oncology*. Synthetic data only. Run the cells in order.

A dose-volume histogram answers the question "what fraction of this structure receives at least this much?" for every dose level. It is the standard summary of a radiotherapy plan, and it deliberately throws away one thing: where inside the structure the dose falls. This lab makes that loss concrete with the smallest possible example.

The first cell builds a two-by-three field `a` of unitless values and its left-right mirror image `b`. The function `curve` reports the fraction of cells at or above three thresholds, which is a three-point cumulative histogram. Before running it, decide whether the two fields can have the same curve.

{{ example.py }}

The two curves are identical, yet the left edge of `a` is all zeros and the left edge of `b` is all ones. Any rearrangement of the cells leaves the curve unchanged, so no histogram can tell these two fields apart. The same argument applies to summaries of pathology heatmaps and of image intensities.

A coded constraint on a named region requires validated geometry. The lab makes no calculation for treatment delivery.

## Investigate

Restrict both curves to the left column. Then compare a separate vertical flip of a. Which differences does the regional summary still miss?

{{ explore.py }}

Summarizing a sub-region restores some location: the left column distinguishes `a` from its horizontal mirror. It does not distinguish `a` from its vertical flip, because that flip only moves values within each column. A regional summary is blind to rearrangement inside the region, whatever the region is.

## Extended example: overlap, volume and frames of reference

Three geometry checks that the chapter relies on. The first shows that the same one-cell shift costs a thin structure half its Dice score and a square one almost nothing. The second shows that a histogram must weight each sample by the physical volume it represents. The third composes the matrices that carry a voxel index from one image grid to another and shows that the two classic mistakes (swapping factors, forgetting an inverse) send a landmark to the wrong place.

{{ recipe_geometry.py }}

## Extended example: events and clocks in surgical video

A detector that never finds a three-minute phase in an hour of video is 95% accurate by frame. Scoring by interval overlap and onset error exposes it. The last part smooths a noisy score with a centered window and with a trailing window: the centered version looks better only because it reads fifteen seconds of the future.

{{ recipe_video.py }}

## Debrief

The left margin distinguishes the horizontal reversal. Moving values vertically still hides differences within each column. Summaries such as histograms, overlap scores and frame accuracy each discard something (location, shape, time), and an evaluation is trustworthy only when it says what was discarded and checks it another way.

## Graduate problem

### A misleading speedup
In 100 manual cases, review takes ten minutes per case. Assistance reduces 95 of them to six minutes and increases five to 70 minutes. Calculate the median, overall time saved and the largest daily workload if the five failures occur together on a ten-case day.

{{ attempt }}

### Worked reasoning
The assisted median is six minutes. Total time is 95 × 6 + 5 × 70 = 920 minutes, saving 80 minutes overall. A day containing all five failures plus five ordinary cases requires 380 minutes versus 100 manually. Staffing and escalation depend on the clustering of difficult cases.

### Engineering exercise
Construct a test for a transform with unequal translations and a 90-degree rotation. Evaluate the two possible orders at a point off the rotation axis. Document how the test would detect a reversed transform convention.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
