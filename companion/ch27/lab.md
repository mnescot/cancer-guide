# Lab 27: Keep delayed outcomes out of the denominator

Companion to Chapter 27, *Monitoring, MLOps and Clinical Governance*. Synthetic data only. Run the cells in order.

This lab builds four small monitoring tools: a status function that refuses to report an event rate until the data can support one, a reconciliation of episode keys against an independent census, a decomposition of a change in event rate into case mix and remainder, and a rehearsal of an alert rule on simulated stable and shifted weeks.

## Part 1: a monitor that knows what it does not know

The function `status` receives the number of episodes the census says to expect, the number the feed delivered, the age of each episode in days since its index event, and each episode's outcome (1, 0, or `None` if not yet known). Nine days is the illustrative maturity rule: a seven-day outcome window plus two days for records to be reconciled. An episode younger than nine days is excluded *even if an event is already recorded*, because including early positives while their event-free contemporaries are still pending would inflate the rate.

Read the function from top to bottom as a sequence of refusals. Each `return` of a string is a state in which a number would be misleading.

{{ example.py }}

The call prints `0.5`: of the three episodes, the one aged eight days is immature and is ignored (its missing outcome is not an error), and the two mature episodes have one event between them. The assertions record two refusals: a feed that delivered nothing when three episodes were expected is a feed problem, and a single immature episode is "pending", which is different from an event rate of zero.

## Investigate: three states that must stay distinct

Test a missing outcome after maturity, a true zero and an empty expected cohort. Before running the cell, write down what you expect in each case, and ask why a genuinely empty day might deserve a different message from an outage.

The second half of the cell addresses a limitation of `status`: it sees only counts, so two rosters with the same number of rows look identical. The function `reconcile` compares the keys themselves, counting how many times each appears on each side.

{{ explore.py }}

The census holds episodes A, B and C; the feed holds A, B and B. The counts agree at three, yet C is missing and B was delivered twice. `reconcile` reports both. Note also that `status(0, 0, [], [])` returns "inspect feed": the helper cannot tell a clinic that was closed from a feed that failed, which is why a production service needs a census that is independent of the scoring pipeline and a calendar of expected service days.

## Part 2: is the population changing, or the relationship?

The next cell implements direct standardization for the two-service example of Section 27.2 and a population stability index (PSI) for a score distribution. `decompose` applies the old service-specific event rates to the new case mix. Whatever change remains after that step cannot be explained by case mix.

{{ recipe_drift.py }}

In the first scenario the crude rate rises from 0.14 to 0.20 and standardization reproduces all six points: nothing has changed within either service. In the second the crude rate reaches 0.25 and five points remain unexplained. The PSI is 0.005 for a stable week and 0.115 for a week with sicker patients. The code cannot say whether a shift matters clinically; it only says where to look.

## Part 3: rehearse the alert rule

The final cell asks how often an alert rule fires when nothing is wrong, and how quickly it fires when something is. It simulates weeks of 200 mature episodes in clusters of five with an intracluster correlation of 0.10, and compares a limit computed as if episodes were independent with one that uses the design effect.

{{ recipe_alerts.py }}

The clustered standard deviation is 6.69 against 5.66 under independence. A two-standard-deviation limit that ignores clustering fires in about 4.8% of stable weeks (one false alarm every 21 weeks); the adjusted limit fires in 2.6% (one every 38 weeks). When the event rate truly rises from 20% to 26%, the adjusted rule signals within four weeks in 88% of simulated runs, with a median delay of two weeks. These three numbers (false-alarm interval, detection probability, delay) are what a governance committee needs in order to approve a threshold.

## Debrief

An empty scheduled day needs an independent census to distinguish an outage from zero demand. A mature missing outcome is a separate reconciliation problem. Matching counts do not establish matching populations. And an alert threshold is a design decision with a measurable false-alarm rate, to be rehearsed on stable data before it is allowed to interrupt anyone.

## Graduate problem

### An alert threshold under dependence
A monitoring set has 200 observations in clusters of five. Assume a common intracluster correlation of 0.10 for event indicators and independence between clusters. At a reference probability of 0.20, compare the standard deviation of the event count with and without clustering.

{{ attempt }}

### Worked reasoning
The independent variance is 200 × 0.2 × 0.8 = 32. The equal-cluster design effect is 1 + 4 × 0.10 = 1.4. The adjusted variance is 44.8, giving standard deviations of about 5.66 and 6.69 respectively. A rule calibrated to independent counts would signal too readily under this positive dependence.

### Incident exercise
Draft a one-page incident record for an upstream coding revision that affects only one clinic. Name the first containment action, evidence needed to bound the affected interval, route for clinical communication and a test that would justify reopening.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
