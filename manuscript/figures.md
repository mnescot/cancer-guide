02|When two records disagree
The horizontal bands show when the same result is visible to two consumers. Compare the information at each dotted forecast time before reading the analysis.
A historical extract taken after hour 13 would show the same withdrawal to both systems. It would supply no evidence of their different states at hours 6 and 11. The overlap of the two solid bands is only two hours. The period from 10 to 13 is especially important because an obsolete value remains visible to the automated consumer.
A useful data quality measure counts actual scoring opportunities during this stale period. Measuring the duration of the delay alone weights a delay at night and one during peak activity equally. Compare the two measures for a service that scores once daily and one that runs continuously.
@@
04|Why specificity dominates at low prevalence
Each curve holds sensitivity at 90% and varies the population prevalence. The curves represent three hypothetical tests. They are not alternative thresholds of one observed classifier.
At prevalence 1%, increasing specificity from 95% to 99% changes the expected number of false positives per 10,000 screens from 495 to 99. Expected true positives stay at 90. Positive predictive value rises from about 15% to almost 48%. The change in specificity is only four percentage points.
A procurement comparison based on these curves would require credible local estimates of both test characteristics and the consequences of additional investigations. Ask how the figure would change if the more specific test detected fewer early-stage cases.
@@
05|When cumulative incidence curves cross
The legend gives the monthly relapse and death hazards in that order. Both are constant within each group. The graph follows people from a shared origin.
At the start, the second group accumulates relapses faster because more people relapse per unit of event-free time. Its higher competing mortality rapidly removes people from the risk set. Near the end of the first six months, the ordering reverses. Extending follow-up makes the first group look progressively worse by cumulative relapse probability alone.
A study reporting only the month-12 comparison would conceal the early ordering. State the time horizon attached to any claim about absolute risk. Pair the relapse figure with a competing mortality curve when communicating the full clinical trade-off.
@@
07|Where additional cells stop helping
These curves use donor variance one and residual cell variance nine. The dotted calculation treats the five donors’ cells as independent observations.
With five donors, the standard error cannot fall below the square root of one-fifth simply by measuring more cells. With ten donors, it approaches the square root of one-tenth. The incorrect independent-cell calculation becomes most confident precisely where its simplifying assumption causes the largest proportional discrepancy.
Draw a vertical line at the first measurement depth where doubling the number of cells reduces the standard error by less than 5%. The answer concerns a mean under a particular variance model. Detecting a rare cell class is a separate design objective and could justify deeper sampling.
@@
08|How shared errors limit fusion
Both component forecasts are assumed unbiased, with error variances 0.04 and 0.09. Moving right increases the weight assigned to the more precise component.
At the right boundary all three curves end at the same loss. The second component is unused, so its correlation with the first ceases to affect performance. With covariance 0.04, the minimum is at the boundary. With negative covariance, errors partially cancel and a mixture can be far more accurate.
A study reporting only two standalone errors cannot tell which curve describes the pair. Estimate their error product on the same independent cases, then assess whether the apparent gain survives the additional variability of estimating the weight.
@@
09|An overlap score hides a missed lesion
Dashed outlines give the two reference regions. Filled areas identify foreground predictions. Each small square represents 100 area units and the larger reference represents 900.
The middle prediction has greater pooled Dice even though it entirely misses the smaller square. In the last panel, 200 units are missing from the larger region but the smaller one is recovered. The clinical question determines whether precise burden estimation or finding each separate focus matters more.
Imagine the smaller region has newly appeared. A reader inspecting only the pooled score might choose a model that systematically fails the very change the service hopes to detect. Extend the example with an isolated false-positive component and calculate both Dice and the number of false marks a reader must dismiss.
@@
10|Will the sampled tiles include the focus?
The slide contains 10,000 eligible tiles. Curves give exact probabilities of drawing no annotated tile under uniform sampling without replacement.
After m draws that all missed, the conditional miss probability on the next draw is 1 - K/(10,000 - m), where K counts annotated tiles. Multiplying these conditional probabilities avoids evaluating enormous binomial coefficients. The scarce five-tile focus remains easy to miss even after a thousand draws.
A claim of nearly perfect detection at small budgets would merit inspection of the sampling strategy and additional cues. The plotted probability limits direct observation of the marked focus under this sampling law. It does not bound classification based on information elsewhere on the slide.
@@
12|What temperature changes
Only two reports compete here. The horizontal coordinate is the similarity of the designated pair minus the similarity of the competing pair.
At zero difference, each candidate gets one-half at every temperature. To the right the designated partner wins. To the left it loses. Cooling steepens the curve, making errors more confident as well as correct retrievals. It never changes the winning candidate for a fixed pair of scores.
Adding another candidate changes the denominator even if the two original scores are unchanged. A probability estimated within a retrieval batch cannot be transported to a larger archive without modeling the candidate set. Contrast this figure with a calibration plot against patient outcomes in Chapter 20.
@@
14|A safety signal without a new focal event
The focal event count remains eight while unrelated reports accumulate for the same product. The comparison product's two cells are held fixed.
The ratio reaches one after 100 additional reports of other events. Continued reporting then produces what could look like a protective association. No change in the underlying focal count was needed. The denominator is composed of other reports, making the statistic sensitive to changes in reporting practice.
For an audit, reconstruct the composition of the report stream before and after publicity. Compare with analyses restricted to a stable reporting channel. Identify which additional data would be required to estimate risk among exposed people.
@@
18|Compare vertically, then compare diagonally
Each line standardizes one strategy to a range of common target populations. The dots show the two different observed mixes in the registry example.
Comparing the dots gives 18% for A and 33% for B. Comparing vertically at any common fraction of higher-risk participants gives lower event frequency for B. The slopes differ because the risk differences within the two strata differ. There is no single universal absolute contrast.
Read the graph at a target fraction of 0.8. The risks are 42% and 33%. The nine-point difference exceeds the 7.5-point difference in an evenly mixed population. Neither comparison adjusts for unmeasured factors that affect treatment choice.
@@
21|The last shard determines release time
Each curve holds single-shard reliability fixed while increasing the number of independent results required for a complete release.
For 100 required shards, even 99% per-shard punctuality gives only about 37% on-time releases. At 99.9% the result rises to about 90.5%. The graph changes the number of required successes without giving smaller shards a performance advantage.
In a real repartitioning experiment both axes of the design change. Smaller shards may finish earlier, incur more queue delay or share a failing dependency. Measure complete-run outcomes and compare the empirical joint behavior with this independence calculation. A departure is evidence to investigate the scheduling and dependency structure.
@@
24|Local progress and global disagreement
All runs start at zero, use learning rate 0.2 and give the two sites equal weight. The horizontal reference at 1.6 marks the exact pooled optimum.
One local update per communication round approaches the joint optimum. With several local updates, the sites move further toward their own minima before averaging. Repeating communication under the same rule leads to a stable value, but the stable value can differ from the pooled optimum.
This graph fixes communication rounds. A six-step run performs six times as many local updates per round. For a resource comparison also plot loss against elapsed time and transmitted bytes. Statistical fidelity and operational cost can favor different settings.
@@
26|The 170 decisions that differ
Every episode belongs to exactly one row. The numerator is the observed event count, and the denominator is the number of people in that agreement category.
Among 85 model-only selections, 51 events occur. The same number of baseline-only selections includes 22 events. Their difference accounts for the entire gain. Those two rows offer an economical starting point for a chart audit of changed decisions.
The largest group, people selected by neither rule, contains 68 events. Ignoring it would make a comparison of two rankings look like an assessment of all unmet need. A redesigned service might change capacity or introduce another support channel. The ranking experiment alone cannot decide between those options.
