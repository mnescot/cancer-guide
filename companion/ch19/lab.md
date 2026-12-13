# Lab 19: Choose an alert denominator

Companion to Chapter 19, *Hematologic Malignancies and Cellular Therapy*. Synthetic data only. Run the cells in order.

An early-warning model on a cellular therapy ward produces alerts, and the ward wants to know two things: how many complications were preceded by a warning, and how many warnings led nowhere. The two questions have different units. Coverage is counted per *event*; workload is counted per *alert*. This lab shows what goes wrong when they are mixed.

The first cell lists six alert hours and three adjudicated episode onsets. The function `summarize` asks, for each onset, whether any alert fell in the `window` hours before it, and separately counts alerts that fall in no such window. Before running it, work out by hand which alerts precede which onset when the window is six hours.

{{ example.py }}

The result `(2, 3, 2)` reads: two of three events had a prior alert, and two alerts were unmatched. The first three alerts all precede the event at hour 5. Counting them as three successes would overstate event coverage, so each event counts once, while each unmatched alert contributes separately to workload. The toy windows do not overlap.

All hours are invented. There is no threshold for clinical escalation here. An actual evaluation needs observation intervals and an adjudicated opportunity to intervene.

## Investigate

Shorten the evaluation window from six hours to three. Which event loses coverage, and which alerts now add to the unmatched count?

{{ explore.py }}

The event at hour 21 loses coverage, because its only alert came six hours earlier. Hours 1 and 15 join hours 32 and 33 as unmatched alerts. The second half of the cell defines `exclusive_hits`, which lets each alert be assigned to at most one event. With one alert at hour 4 and onsets at hours 5 and 8, the any-alert rule reports two covered events and the one-to-one rule reports one. Neither is wrong; they answer different questions, and a report must say which was used.

## Extended example: states between visits

A patient in remission at two consecutive visits may have relapsed and recovered in between. This recipe sets up a three-state transition matrix, computes the probability of being in remission after two intervals (0.67) and of never having left it (0.64), separates first relapse from death as competing events, and confirms the arithmetic by simulation.

{{ recipe_multistate.py }}

## Extended example: replaying an alert policy

The last recipe starts with two hand calculations from the chapter (the chance of at least one false flag in 24 independent hourly looks, and alert burden per person versus per patient-day) and then replays a threshold policy over simulated hourly scores for sixty patients, with and without a six-hour quiet period after each alert.

{{ recipe_alerts.py }}

The quiet period halves the false alerts per patient-day. It also lowers sensitivity, because an earlier false alert can silence the only warning that would have fallen inside an event's window. A suppression rule has to be replayed in time order to see this; it cannot be worked out from alert counts alone.

## Debrief

Events are the unit of coverage and alerts are the unit of workload. The matching rule, the window, the suppression interval and the denominator (people or observed patient-days) each change the headline figure, so all four belong in the evaluation protocol before any data are examined.

## Graduate problem

### The disappearing denominator
A service observes 50 people for two days each and ten people for ten days each. The groups generate ten and twenty unmatched alerts respectively. Compare group burden per person and per patient-day. Which denominator should an operations team use to estimate staff workload?

{{ attempt }}

### Worked reasoning
The short-stay group averages 0.2 alerts per person and 0.10 per patient-day. The long-stay group averages two per person and 0.20 per patient-day. The ratio falls from ten to two. For expected work during a staffed shift use observed time, census, temporal clustering and handling duration. Retain the person-level total to describe cumulative burden.

### Method exercise
Draw two event windows that overlap and place one alert inside both. Implement both a one-to-one and a many-to-one matching convention. Compare reported sensitivity and explain which convention reflects a real review action.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
