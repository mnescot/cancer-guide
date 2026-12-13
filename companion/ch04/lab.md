# Lab 4: Replay a correction

Companion to Chapter 4, *Clinical Data: Records, Standards and Time*. Synthetic data only. Run the cells in order.

A model that runs at 08:00 can use only what had reached it by 08:00. This lab rebuilds that view of the past from a history of record versions. Each tuple in `rows` is one version of a fact and carries five fields: a fact key, the event hour (when the thing happened), the release hour (when this version became available), the value, and a revision number. A value of `None` marks a withdrawal. To keep the first cell small, release is taken to be the moment the model can see a version, and the source is assumed to release revisions in order.

The function `snapshot(t)` applies three steps in a fixed order. *Visibility*: ignore versions released after `t`. *Authority*: keep the latest visible version of each fact. *Eligibility*: only then drop a fact whose chosen version is a withdrawal or whose event time is after `t`.

{{ example.py }}

At hour 5 both facts have their original values. At hour 8, `x` is still 7.0 because its correction is not released until hour 9, and `y` has disappeared because its latest visible version is a withdrawal. A table holding only the final state would show `x` as 8.0 and no `y` at all, and would be wrong on both counts for a prediction at hour 8.

## Investigate

Three probes of the same function. First the rows are reversed, to confirm that the answer does not depend on the order in which messages happen to be stored. Then the boundary is tested: is a version released at exactly hour 9 used at hour 9? Finally a new fact `z` is added whose second revision moves its event from hour 1 to hour 9. Before running the cell, work out by hand what `snapshot(8)` should return for `z`.

{{ explore.py }}

The comparison `release > t` is inclusive of the boundary, so the correction to `x` is used at hour 9; a strict rule would keep 7.0. Either rule is defensible, but training and deployment must use the same one. For `z`, the correction is visible at hour 8 and says the event has not happened yet, so the fact is absent. An implementation that filtered on event time *before* choosing the latest version would have returned the obsolete 4.0.

## Extended example: the same join in SQL

Production feature tables are built in a database. This cell loads the same rows into an in-memory SQLite database and expresses the three steps with a window function: `ROW_NUMBER()` numbers the visible versions of each fact from newest to oldest, the outer query keeps number 1, and only then tests event time and withdrawal. The loop asserts that SQL and Python agree at every hour from 0 to 10.

{{ recipe_sql.py }}

Try moving `event <= :t` into the inner `WHERE` clause. The assertion fails at hour 8: the query has revived the superseded value of `z`.

## Extended example: two consumers, one feed

Release by the laboratory is not arrival at every system. Here each message records when the clinician portal and the analytics warehouse first held it. A tumor-marker result is released at hour 5, reaches the warehouse at hour 8, is withdrawn at hour 10, and the withdrawal reaches the warehouse at hour 13. A second fact, `hgb`, has its two revisions delivered to the warehouse in the wrong order. Visibility now uses the consumer's arrival time, and authority uses the source's revision number.

{{ recipe_actors.py }}

At hour 11 the portal shows the withdrawal while the warehouse still serves 61.0: a correct query on stale data. The replayed first revision of `hgb` does not displace the second. The last lines count scoring runs that fall in the stale hours 10 to 12: none for a daily 08:00 run, three for an hourly one. The delay is the same; the exposure differs.

## Extended example: a cohort and three ways to attach a result

This cell scales up to one morning's cohort of 600 discharges. The cohort and its label are defined first, from the decision specification, and a laboratory value is then attached by a left join under three rules: the final state (no time restriction), event time (collected before the index time) and release time (released before the index time). Patients who return to hospital have blood drawn at that visit, after the index time.

{{ recipe_cohort.py }}

The cohort has the same 593 rows under every rule, because it is built before any feature is attached. The final-state rule gives an AUC near 0.98: it is reading blood counts taken at the very visit it claims to predict. The event-time rule looks honest but supplies a value for 540 people, 65 more than the 475 the live system could have scored at the index time.

## Debrief

Keep every version of every fact. Apply visibility, then authority, then eligibility. Test the boundaries with cases small enough to work out by hand, and check two implementations against each other. Define the cohort before the features, and report how many members could not be given a value.

## Graduate problem

### A disappearing result
A test performed at hour 2 is released at 5, ingested at 8 and withdrawn at 10. The withdrawal arrives in the warehouse at 13. For forecasts at hours 6, 9, 11 and 14, derive separate visibility sequences for the clinical portal and warehouse. Assume immediate portal publication.

{{ attempt }}

### Worked reasoning
The portal shows the original at 6 and 9, then the withdrawal at 11 and 14. The warehouse shows no result at 6, the original at 9 and 11, and the withdrawal at 14. A model run at 11 used a stale value even though its warehouse query was correct. Assess the exposure to stale results by intersecting each correction delay with actual scoring times.

### Data engineering exercise
Add an ingestion delay to `recipe_cohort.py` (a result is usable only six hours after release) and report how many cohort members can still be scored. Then add to `recipe_actors.py` a correction that changes an event time, and check that selecting the authoritative visible version precedes filtering on that revisable date.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
