# Lab 6: Price a referral threshold

Companion to Chapter 6, *Screening and Early Detection at Low Prevalence*. Synthetic data only. Run the cells in order; later cells reuse names defined in earlier ones.

## One screening round in expected counts

We screen 10,000 people for a cancer that 1% of them have, with a test that has 90% sensitivity and 95% specificity. The function `screen` returns the *expected* numbers of true and false positives. Expected counts can be fractional, so the code keeps full precision and rounds only when printing.

The function `net` computes net benefit: true positives per person, minus false positives per person multiplied by the exchange rate `t / (1 - t)`. Here the test is fixed, and `t` is a statement about preferences: the probability of cancer at which a person and their clinician would just be willing to accept a referral. Changing `t` does not change the test's sensitivity in this experiment.

{{ example.py }}

The first number is the positive predictive value: 90 of 585 referrals, about 15%, are cancers. The second is the net benefit at `t = 0.10`: 0.0035 per person, equivalent to finding 35 cancers per 10,000 people screened with no false positives at all. The assertion records the referral workload, 585 per round. A diagnostic service with 400 slots per round would be short by 185 referrals in expectation.

## Investigate: the same test at three prevalences

Evaluate the same test at 0.1%, 1% and 5% prevalence. Before running the cell, predict the sign of the net benefit at each prevalence. At `t = 0.10`, where would referring nobody be preferable?

{{ explore.py }}

Each line shows the prevalence, the net benefit of acting on the test, and the net benefit of referring everyone without testing. At 0.1% prevalence the weighted cost of false positives exceeds the true positives and the net benefit is negative: under this preference, referring nobody (net benefit zero) is the better policy. Referring everyone is worse than referring nobody at all three prevalences, because each is below the 10% threshold.

## Extended example: repair a distorted risk scale

A model can rank people correctly and still state the wrong probabilities. This cell simulates a score whose logit is too spread out and shifted, learns a two-parameter logistic correction (an intercept and a slope) on 800 people, and evaluates it on a different 800. In practice both sets must also be independent of the data used to train the base model.

{{ recipe_calibrate.py }}

The ROC AUC is 0.736 before and after, because a monotone correction cannot change the order of the scores (the first assertion checks this). The Brier score falls from 0.232 to 0.156. The fitted slope is well below one, which says that the original predictions were too extreme. The last line counts people above a fixed probability cutoff of 0.20 before and after: a service that refers by a fixed cutoff receives a very different workload once the probabilities are honest, while a service that refers a fixed number of people would select exactly the same individuals.

## Extended example: sensitivity when only some negatives are verified

Everyone who is flagged gets the reference test; only a random tenth of the unflagged people do. Counting only verified cases makes the screen look much better than it is. Weighting each sampled miss by the inverse of its sampling probability repairs the estimate.

{{ recipe_verify.py }}

Among verified people, 50 of 55 cancers were flagged (91%). But each of the 5 sampled misses stands for 10 unflagged people, so the estimated number of missed cancers is 50 and the weighted sensitivity is 50%.

## Extended example: a decision curve for a risk score

The first cell priced a single binary test. A risk model offers a whole family of operating points, one per threshold. This cell simulates a calibrated model in a population with about 2% prevalence, tabulates referrals, true positives, false positives and PPV at five thresholds, and compares the model's net benefit with that of referring everyone. It also defines `shift_prior`, which moves a probability from one prevalence to another.

{{ recipe_curve.py }}

Read down the table: as the threshold rises, referrals fall steeply, PPV rises, and the advantage of the model over "refer everyone" grows. At a threshold near the prevalence, referring everyone has net benefit close to zero. The last line reproduces the chapter's case-control example: a probability of 0.80 learned at 50% prevalence corresponds to about 0.039 at 1% prevalence.

## Extended example: survival improves although no one lives longer

This simulation gives every tumor a preclinical phase (the *sojourn time*) and a fixed date of death that screening cannot change. Annual screening then moves many diagnoses earlier. Compare five-year survival measured from diagnosis with and without screening, and compare the tumors that screening finds with those it misses.

{{ recipe_leadtime.py }}

Five-year survival more than doubles under screening, and the mean time of death is identical in both worlds: the whole gain is lead time. The last two lines show length bias. Screen-detected tumors have much longer sojourn times, and because slow tumors were given longer survival in this simulation, they do better even when the clock starts at the symptom date for everyone.

## Debrief

At 0.1% prevalence the weighted cost of false positives exceeds the true positives, so no referral gives the higher net benefit under this particular preference model. Recalibration changes probabilities and workloads at a fixed cutoff, not rankings. Verification restricted to flagged people inflates sensitivity. And survival from diagnosis is not evidence that screening saves lives.

## Graduate problem

### Planning confirmatory capacity
A second region screens 20,000 people at prevalence 0.5%. It can process 300 referrals. The team hopes for 85% sensitivity. Derive the required specificity and expected positive predictive value at the capacity boundary. Explain why these calculations cannot establish feasibility.

{{ attempt }}

### Worked reasoning
There are 100 expected cases. Finding 85 leaves 215 slots for 19,900 people without disease. Specificity must reach at least 1 - 215/19,900, approximately 98.92%. At the boundary the positive predictive value is 85/300, approximately 28.3%. The model may have no operating point this good, and monthly counts fluctuate around their expectation.

### Study design exercise
Design an outcome verification sample that includes unflagged people. State the selection probability for each stratum and how the inverse probabilities would recover a population estimate. Identify a source of loss to follow-up that weighting on score alone cannot address.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
