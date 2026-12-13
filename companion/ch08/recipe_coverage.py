# A coverage-only control for a cohort assembled across two panel versions.
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import cross_val_predict

rng = np.random.default_rng(8)
n, genes, old_panel = 1200, 40, 20
new_era = rng.random(n) < 0.5                 # specimen run on the new panel
truth = rng.random((n, genes)) < 0.15         # alterations that really exist
covered = np.ones((n, genes), dtype=bool)     # the callable mask
covered[~new_era, old_panel:] = False         # old panel lacks genes 20 to 39
calls = np.where(covered, truth, np.nan)      # NaN = not tested

# Outcome: better in the new era (a new treatment arrived with the new
# panel) and modestly better with an alteration in gene 0. Genes 20 to 39
# have no effect at all.
logit = -1.5 + 2.0 * new_era + 1.5 * truth[:, 0]
response = rng.random(n) < 1 / (1 + np.exp(-logit))


def cv_auc(features, rows=slice(None)):
    """Cross-validated AUC, optionally scored on a subset of specimens."""
    model = LogisticRegression(C=0.2, max_iter=500)
    p = cross_val_predict(model, features, response, cv=5,
                          method="predict_proba")[:, 1]
    return roc_auc_score(response[rows], p[rows])


zero_filled = np.nan_to_num(calls)            # "absent call" coded as 0
mask_only = covered.sum(axis=1, keepdims=True).astype(float)
common = zero_filled[:, :old_panel]           # region both panels measured

results = {
    "zero-filled calls, all genes": cv_auc(zero_filled),
    "coverage only (no biology)": cv_auc(mask_only),
    "common region only": cv_auc(common),
    "zero-filled, scored in old era": cv_auc(zero_filled, ~new_era),
    "zero-filled, scored in new era": cv_auc(zero_filled, new_era),
}
for name, value in results.items():
    print(f"{name:32} AUC {value:.3f}")

# Most of the zero-filled model's apparent skill is knowledge of the panel:
# coverage alone does nearly as well, and within either era, where coverage
# is constant, the same predictions discriminate much less.
overall = results["zero-filled calls, all genes"]
assert results["coverage only (no biology)"] > 0.65
assert overall > results["common region only"] + 0.10
assert max(results["zero-filled, scored in old era"],
           results["zero-filled, scored in new era"]) < overall - 0.05
