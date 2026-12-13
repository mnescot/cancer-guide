# Lab 30 · From six reports to a decision memo

Companion to Chapter 30, *Using Codex and the Life Science Research Plugin*. This notebook runs offline on invented records. It needs neither product. Nothing here queries a database or estimates a real clinical effect.

## 1. Establish the search boundary

A colleague offers the first three reports in a six-report search. The plugin preview could contain the entire page. Does the page contain the entire search? Predict what happens if you pass only the first page to the collector. A page here is a teaching representation of an already frozen search.

{{ example.py }}

Investigate a missing page. Catch the exception from calling the collector on just the first page. Explain why this outcome must remain distinct from an empty search.

{{ attempt }}

## 2. Change the unit that receives weight

Each fictional trial compares a review policy with usual practice. Each arm has 100 participants and complete ascertainment. Positive differences mean more recorded events on the policy arm. Only randomized seven-day comparisons are eligible. A reviewer has reconciled report and trial identifiers, endpoint definitions and arm direction.

{{ explore.py }}

Write down the four eligible report contrasts. Compute the average once per report, then once per trial. Explain the sign change and whether it supports a clinical claim.

{{ attempt }}

## 3. Test the design

Before running this cell, predict which change should halt the calculation and which should leave it invariant. Consider a second report with different counts for the same endpoint and a new copy of an existing report.

{{ recipe_checks.py }}

The interval assumes independent binomial observations and fixed, independent trials. It does not cover search omissions, mistaken links or transport to another setting.

## 4. Reopen a decision

A reviewer finds a revised count for report R6. Which cached results become stale even if the report list is unchanged?

{{ recipe_update.py }}

## 5. Write the handoff

Draft three sentences for Wexcombe. State the eligible denominator, describe the sensitivity to revision and name a comparison the committee still needs. If using Codex, ask for an independent calculation from the rows before showing it the expected mean. No external request is necessary.

{{ attempt }}

## Worked reasoning

Four reports describe three eligible trials. Counting trial A twice gives (−10 − 10 + 4 + 8)/4 = −2 percentage points. Counting each trial once gives (−10 + 4 + 8)/3, about +0.667 points. The revision changes C to +5 and the mean to −0.333 points. None of these simulated results establishes prevention of visits. Wexcombe needs a comparison of the two actual review policies with equal staffing and independent outcome ascertainment. A failed lookup would leave the evidence question open.
