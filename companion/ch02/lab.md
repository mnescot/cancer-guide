# Lab 2: Fit, break and repair a model

Companion to Chapter 2, *Machine Learning Foundations for Oncology*. Synthetic data only. Run the cells in order; later cells use variables defined in earlier ones.

This lab builds one logistic regression model and uses it to demonstrate the chapter's main ideas. The first cell simulates 4,000 patients whose outcomes come from a logistic model with known weights, fits the model by gradient descent written out in full, and checks the result against scikit-learn.

{{ example.py }}

The hand-written optimizer and the library agree. The fitted weights are close to the true ones and not equal to them: that gap is sampling error, which optimization cannot remove.

## Investigate

What happens to training loss and to held-out loss as features that carry no information are added? Predict the direction of each before running the cell.

{{ explore.py }}

Training loss falls to zero while held-out loss climbs. Regularization (smaller `C` in scikit-learn) recovers most, not all, of the damage.

## Extended example: discrimination is not calibration

Multiplying every score by three cannot change the order of patients. Check what it does to the AUC, to the Brier score, and to the agreement between predicted and observed rates.

{{ recipe_calibration.py }}

## Extended example: learning the capture process

Two regions have the same true risk. Events are recorded 90% of the time in one and 50% of the time in the other. What does a model fitted to the records conclude?

{{ recipe_observation.py }}

The model reproduces the recorded rates exactly. A larger sample would only make it more certain of the same wrong answer.

## Extended example: a small neural network

The outcome here depends on whether two features have the same sign, a pattern no weighted sum can capture.

{{ recipe_network.py }}

## Debrief

Four habits follow from this lab. Judge a model on patients it was not fitted to. Report calibration alongside discrimination. Ask what process produced the labels before trusting what a model learned from them. And compare any complex model with a simple one on held-out data before believing that the complexity earned its keep.

## Graduate problem

### AUC and calibration by hand
A model assigns these probabilities. Patients with the event: 0.8, 0.7, 0.3, 0.2. Patients without: 0.6, 0.5, 0.4, 0.1, 0.1, 0.05. Compute the AUC by counting pairs, then the sensitivity and specificity at a threshold of 0.45. Verify with `roc_auc_score`.

{{ attempt }}

### Worked reasoning
There are 24 event/non-event pairs. The events at 0.8 and 0.7 outrank all six non-events; those at 0.3 and 0.2 outrank three each. AUC = 18/24 = 0.75. At 0.45 the model flags two events and two non-events: sensitivity 2/4 = 0.50, specificity 4/6 = 0.67.
