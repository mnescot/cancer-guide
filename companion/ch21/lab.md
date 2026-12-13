# Lab 21: Find a tipping point

Companion to Chapter 21, *Survivorship, Supportive Care and Patient-Reported Outcomes*. Synthetic data only. Run the cells in order.

This lab is about one question: what can a set of returned questionnaires tell us about the people who did not return one? It has three parts. The first uses five people and no libraries, so that every number can be checked by hand. The second reproduces the chapter's contact-mode example. The third simulates a cohort of 4,000 so that we can watch three estimators succeed and fail under the three missing-data mechanisms of Section 21.4.

## Part 1: five people, two of them silent

Five survivors rated their symptom burden on a fictional scale from 0 (none) to 10 (worst) before a supportive-care program began. `before` holds those scores. `after` holds the scores at follow-up, and two of them are `nan`: those people did not answer. The array `observed` marks who answered.

The function `change(fill)` asks a "what if" question. It writes the same value, `fill`, into both empty slots and returns the mean change for all five people. It does not claim that the value is true. It shows what the cohort result would be *if* the missing answers averaged that value.

{{ example.py }}

The three people who answered each improved by one point, so the paired change among responders is −1.0. The second line gives the most extreme results the scale allows: if both silent people scored 0 the cohort improved by 3.6 points on average, and if both scored 10 it worsened by 0.4. The data alone cannot exclude either. These two numbers are *bounds*, and they describe what is unknown because answers are absent. They are not a confidence interval: collecting more people with the same response pattern would not narrow them.

A proposed fill value is a sensitivity assumption. It should never be stored as an observed patient response.

## Investigate

Vary the average missing value from zero to ten. At what value does the estimated mean change cross zero?

{{ explore.py }}

The change is exactly zero when the two silent people average 9. That is the *tipping point*. Both of them started high (7 and 8), so a follow-up average of 9 means that they worsened by one and a half points on average. Whether that is plausible is a clinical question, not a statistical one, and it is the question to bring to the clinic team and to patient partners.

## Part 2: when one contact mode answers less often

The chapter's survivorship clinic invited 80 people who chose a web form and 20 who chose a telephone interview. Telephone responders report a higher burden and respond less often. The code computes the mean three ways: from the returned questionnaires only; standardized to the enrolled mix, which assumes that non-responders resemble responders who chose the same mode; and with the twelve missing telephone responders assumed to be two points worse than those who answered.

{{ recipe_standardize.py }}

The three answers are 3.40, 3.80 and 4.04. A service that acts when the mean burden exceeds 4 would reach different decisions depending on an assumption about twelve people nobody heard from. The last line turns that around: a shift of about 1.67 points among those twelve is enough to reach the threshold.

## Part 3: three mechanisms, three estimators

Now a larger cohort, in which we know every follow-up score because we generated it, and then hide some. Under MCAR a coin decides who answers. Under MAR the chance of answering falls with the *baseline* score, which we always hold. Under MNAR it falls with the *follow-up* score itself, which is exactly what goes missing. For each mechanism the code computes the complete-case mean, an inverse-probability-weighted mean, and a multiply imputed mean, and compares each with the truth.

{{ recipe_mechanisms.py }}

Read the table by rows. With MCAR, all three estimates sit on the truth (4.53). With MAR, the complete-case mean is too low by about 0.3 points, and both methods that use the baseline score repair it. With MNAR, the same two methods close less than half of the gap: they can only use what was observed, and the reason for silence was not observed. The final block adds a constant, delta, to the imputed values. The estimate reaches the truth when non-responders are assumed to be about one point worse than the model predicts. In real data we would not know which delta is right, which is why a sensitivity analysis reports the whole range.

## Debrief

In Part 1 the missing average must be nine for no change, and values above nine reverse the direction. These are scenarios for a bounded fictional scale. The larger simulation makes the same point at scale: methods that assume MAR are worth using, because they remove the part of the bias that observed history explains, but no method can certify that the assumption holds. The honest product of a missing-data analysis is a statement of what would have to be true about the silent group for the conclusion to change.

## Graduate problem

### Estimating with unequal response
There are 80 people in a lower-burden group and 20 in a higher-burden group. Sixty and five return questionnaires, with respective means of three and nine. Compute the complete-case mean and the mean standardized to the enrolled groups.

{{ attempt }}

### Worked reasoning
The complete-case mean is (60 × 3 + 5 × 9)/65, or about 3.46. Standardization gives 0.8 × 3 + 0.2 × 9 = 4.2. The latter assumes the five higher-burden respondents represent all twenty in that stratum. A response probability of one-quarter calls for careful assessment of that assumption.

### Patient partnership exercise
Draft two short descriptions of the uncertainty for a patient advisory group. Ask which missing experiences are most important to investigate, which contact routes are acceptable and what constitutes meaningful resolution from the patient's perspective.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
