# Batch effects: what a classifier learns when run and outcome coincide.
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold

n, proteins = 400, 40


def simulate(design, effect, rng):
    """Return (abundance matrix, relapse, instrument run) for one study."""
    relapse = np.arange(n) % 2 == 1
    if design == "confounded":               # every relapse sample in run 2
        run = relapse.astype(int)
    else:                                    # balanced: runs split each group
        run = (np.arange(n) // 2) % 2
    x = rng.normal(size=(n, proteins))
    x += run[:, None] * rng.normal(0.0, 1.0, proteins)   # run shifts all
    x[:, :5] += effect * relapse[:, None]                # biology: 5 proteins
    return x, relapse, run


def cv_auc(x, target, run=None):
    """Five-fold AUC. If `run` is given, subtract each run's mean first,
    estimating the means on the training fold only."""
    scores = np.zeros(n)
    folds = StratifiedKFold(5, shuffle=True, random_state=0)
    for train, test in folds.split(x, target):
        xt, xv = x[train].copy(), x[test].copy()
        if run is not None:
            for r in np.unique(run):
                mean = x[train][run[train] == r].mean(axis=0)
                xt[run[train] == r] -= mean
                xv[run[test] == r] -= mean
        model = LogisticRegression(C=0.1, max_iter=1000).fit(xt, target[train])
        scores[test] = model.predict_proba(xv)[:, 1]
    return roc_auc_score(target, scores)


results = {}
print("design      biology  run AUC  relapse AUC  after centering")
for design in ("confounded", "balanced"):
    for effect in (0.0, 0.6):
        rng = np.random.default_rng(10)
        x, relapse, run = simulate(design, effect, rng)
        row = (cv_auc(x, run), cv_auc(x, relapse), cv_auc(x, relapse, run))
        results[design, effect] = row
        print(f"{design:11} {'yes' if effect else 'none':7}  {row[0]:.2f}"
              f"     {row[1]:.2f}         {row[2]:.2f}")

# With run and outcome confounded, the classifier is near-perfect even when
# there is no biology at all, and centering cannot tell the two apart.
assert results["confounded", 0.0][1] > 0.95
assert abs(results["confounded", 0.6][2] - 0.5) < 0.1
assert results["balanced", 0.0][2] < 0.6 < results["balanced", 0.6][2]
