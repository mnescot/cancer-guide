# Lab 5: A model that memorizes people

Companion to Chapter 5, *Frameworks, Libraries and Honest Validation*. Synthetic data only. Run the cells in order.

How a dataset is split decides what a validation score means. This lab builds data in which the truth is known, so that the size of each mistake can be read off directly.

The first cell creates 80 people. Each receives a random feature vector and a random label, so the features carry no information about the label and no model should beat chance. Each person then contributes four identical rows. A nearest-neighbor classifier is scored by four-fold cross-validation twice: once with rows shuffled at random (`KFold`) and once with all of a person's rows kept in the same fold (`GroupKFold`).

{{ example.py }}

Random row folds report perfect accuracy on coin-flip labels: every test row has an identical twin in the training data. Grouped folds report about one half, which is the truth. The whole gap is produced by the split.

## Investigate

Real repeated records are never exact copies. This cell adds a tiny amount of independent noise to every row, confirms that no two rows are identical any more, and repeats the comparison. Predict the result before you run it: would removing exact duplicates have protected the study?

{{ explore.py }}

Nothing changes. Each person's rows are no longer duplicates, but they remain far closer to one another than to anyone else's rows, so the nearest neighbor is still a sibling. De-duplication is not a substitute for grouping on the person identifier.

## Extended example: selection and tuning inside the folds

Grouping rows is not enough if something was learned from all the data before the split. Here 60 patients contribute two samples each with 1,000 features, five of which carry a weak real signal. The cell measures four things: (1) features chosen using every label, then cross-validated; (2) the same selection as a pipeline step, refitted in each training fold; (3) the best score of a grid search; (4) the same search nested inside outer folds. All folds are grouped by patient.

{{ recipe_nested.py }}

Selecting features outside the folds reports an AUC above 0.9 where the honest figure is below 0.7, even though the folds were grouped. The best score of the flat search is a little higher than the nested estimate, because it is the maximum of nine noisy numbers. The nested figure is the one that describes the whole procedure.

## Extended example: whose average, whose uncertainty

The next cell first checks a hand calculation: one patient with 20 records and four with one record each. It then simulates 120 people, half with ten visits and half with two, obtains out-of-fold predictions with grouped cross-validation, and compares two averages of the loss and two bootstrap intervals for the AUC: one that resamples rows and one that resamples whole patients.

{{ recipe_bootstrap.py }}

The row-weighted loss is lower than the patient-weighted loss because the model does better on the frequently seen patients, who contribute most rows. The two bootstrap intervals share a point estimate, but the patient-level interval is more than twice as wide: there are 120 independent people here, not 720 independent rows.

## Extended example: a neural baseline

A fresh problem with one row per person. The label is 1 when two features have the same sign, a rule that no single linear boundary can express. The cell trains a small network with the standard PyTorch loop: clear gradients, compute the loss on logits, back-propagate, step. Evaluation happens under `eval()` and `inference_mode()`, and probabilities are computed only there.

{{ recipe_torch.py }}

Try replacing the network with a single `nn.Linear(4, 1)`: accuracy drops to about one half. Always compare a flexible model with a simple baseline on the same held-out people.

## Extended example: test the loss before training

`BCEWithLogitsLoss` expects logits. This cell tests the boundary without any optimization: with logits of zero both examples must have a loss of log 2; raising the positive example's logit to 10 must shrink its loss and leave the other unchanged; and a batch of one must keep its shape. It reuses `torch` and `nn` from the previous cell.

{{ recipe_verify.py }}

No output means every assertion passed. If a sigmoid had been inserted before the loss, the second assertion would fail, because the loss of a positive example could never fall below 0.313.

## Debrief

Keep the person key and split on it, even after de-duplication. Put every step that learns from data inside the pipeline. Estimate a tuned procedure with nested folds. Resample people, not rows. And test the loss boundary before spending compute on training.

## Graduate problem

### The hidden unit of weighting
One patient has 20 records with mean loss 0.1. Four others have one record each with loss 0.6. Compute the average loss under row and patient weighting. Which quantity would you report for an application that gives one prediction at enrollment?

{{ attempt }}

### Worked reasoning
A row average gives (20 × 0.1 + 4 × 0.6)/24, about 0.183. Equal patient weighting gives (0.1 + 4 × 0.6)/5, or 0.5. The second gives the appropriate balance between people. For enrollment, even that answer requires a further restriction. Use each person's actual enrollment prediction, since later records may be easier to classify.

### Programming exercise
In `recipe_bootstrap.py`, give every person the same observation noise and rerun. Do the row-weighted and patient-weighted losses still differ? Does the patient-level interval remain wider than the row-level one? Explain why one difference disappears and the other does not.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
