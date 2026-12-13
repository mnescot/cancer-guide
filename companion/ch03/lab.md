# Lab 3: Spend two calls

Companion to Chapter 3, *Framing the Clinical Question*. Synthetic data only. Run the cells in order.

Four discharged patients, A to D, are eligible for a follow-up call and the team can make two calls. The first list, `usual`, holds each person's probability of an unplanned visit under usual care. The second, `called`, holds the probability if that person receives a call. Their difference is the *benefit* of calling. In real records we would never see both numbers for the same person; the simulation supplies them so that we can compare two ways of ranking.

Sorting by `usual` ranks by baseline risk, which is what an ordinary prediction model estimates. Sorting by `benefit` ranks by the quantity the service actually cares about. The function `select` returns the chosen pair and the expected number of visits averted.

{{ example.py }}

The risk ranking chooses A and C and averts 0.03 expected visits. The benefit ranking chooses B and D and averts 0.17. The highest-risk patient, A, is almost unaffected by the call.

## Investigate

Vary capacity from one to four. When do both policies have the same total benefit? Explain why this is a poor test of whether a model should be deployed.

{{ explore.py }}

## Extended example: when calls take different amounts of time

Ranking by gain is optimal only when every call uses the same share of capacity. Here three calls need 30, 20 and 20 minutes and the team has 40. A greedy pick of the largest gain wastes ten minutes; dynamic programming finds the best feasible set.

{{ recipe_knapsack.py }}

## Extended example: the denominator of a replay

Twelve people are on the 08:00 roster, but two could not be scored. The model list is compared with the list staff actually used. Note which denominator each capture figure uses, and that the whole difference between the two lists comes from the people only one of them selected.

{{ recipe_replay.py }}

## Debrief

With four slots everyone is called, so any ranking averts the same total: equal totals follow mechanically when capacity is not binding. A model earns its keep only where capacity forces a choice. And the benefits here were stipulated; in a real service they would need causal evidence from a comparison of alternative actions.

## Graduate problem

### Can a replay penalize good care?
Two lists share 40 patients. Each also selects 20 different people. There are four observed events unique to the staff list and seven unique to the candidate list. Calculate the gain in event capture per 100 reviews. Suppose outreach prevented five events in the staff-only group. Recalculate the comparison against hypothetical untreated outcomes, assuming no other changes.

{{ attempt }}

### Worked reasoning
The common cases cancel. The observed difference is three events among 60 reviews, or five per 100. Adding back five events gives nine in the staff-only group and seven in the candidate-only group. The difference becomes minus two among 60, or about minus 3.33 per 100. The reversal is a sensitivity analysis. The five prevented events were stipulated, so neither contrast establishes treatment benefit.

### Seminar question
Specify how you would measure an encounter that represents appropriate escalation. Decide who would adjudicate it, which material they would see and how knowledge of the model's recommendation might change their judgment.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
