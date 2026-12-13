# Calibrate on a distinct subset using logistic recalibration.
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, brier_score_loss

rng = np.random.default_rng(113)
x = rng.normal(size=1600)
y = rng.binomial(1, 1 / (1 + np.exp(1.6 - x)))
score = (2.2*x - .6).reshape(-1, 1)
cal = LogisticRegression(C=1000).fit(score[:800], y[:800])
before = 1 / (1 + np.exp(-score[800:, 0]))
after = cal.predict_proba(score[800:])[:, 1]
truth = y[800:]
for s in (before, after):
    print(round(roc_auc_score(truth, s), 3),
          round(brier_score_loss(truth, s), 3))
assert np.array_equal(before.argsort(), after.argsort())
assert brier_score_loss(truth, after) < brier_score_loss(truth, before)
