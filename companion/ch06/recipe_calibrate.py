# Calibrate on a distinct subset using logistic recalibration.
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, brier_score_loss

rng = np.random.default_rng(113)
x = rng.normal(size=1600)
y = rng.binomial(1, 1 / (1 + np.exp(1.6 - x)))     # true logit: x - 1.6
score = (2.2*x - .6).reshape(-1, 1)                # model logit: too extreme
# Fit intercept and slope on the first 800 people; test on the other 800.
cal = LogisticRegression(C=1000).fit(score[:800], y[:800])
before = 1 / (1 + np.exp(-score[800:, 0]))
after = cal.predict_proba(score[800:])[:, 1]
truth = y[800:]
for s in (before, after):
    print(round(roc_auc_score(truth, s), 3),
          round(brier_score_loss(truth, s), 3))
print("slope", round(float(cal.coef_[0, 0]), 2),
      "intercept", round(float(cal.intercept_[0]), 2))
print("above 0.20:", int((before > .2).sum()), "->", int((after > .2).sum()))
assert np.array_equal(before.argsort(), after.argsort())
assert brier_score_loss(truth, after) < brier_score_loss(truth, before)
