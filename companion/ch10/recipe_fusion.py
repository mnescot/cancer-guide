# Early, intermediate and late fusion compared on the same held-out donors.
import numpy as np
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(100)
n, dev = 1500, slice(0, 1000)                # the last 500 donors are held out
test = slice(1000, n)

# Three hidden factors per donor: one seen by both assays, one only by
# RNA, one only by protein. All three contribute to the outcome.
shared, rna_only, prot_only = rng.normal(size=(3, n))
rna = (np.outer(shared, rng.normal(size=400)) * 0.35
       + np.outer(rna_only, rng.normal(size=400)) * 0.5
       + rng.normal(size=(n, 400)))                       # 400 transcripts
prot = (np.outer(shared, rng.normal(size=30)) * 0.35
        + np.outer(prot_only, rng.normal(size=30)) * 0.35
        + rng.normal(size=(n, 30)))                       # 30 proteins
risk = 1.0 * shared + 1.0 * rna_only + 1.0 * prot_only
y = rng.random(n) < 1 / (1 + np.exp(-risk))


def classifier(*steps):
    return make_pipeline(StandardScaler(), *steps,
                         LogisticRegression(C=0.05, max_iter=2000))


def held_out(model, x):
    return model.fit(x[dev], y[dev]).predict_proba(x[test])[:, 1]


both = np.hstack([rna, prot])
scores = {
    "RNA only": held_out(classifier(), rna),
    "protein only": held_out(classifier(), prot),
    "early (concatenate)": held_out(classifier(), both),
    "intermediate (8 factors)": held_out(classifier(PCA(8)), both),
}
# Late fusion: stack out-of-fold scores of the two single-assay models.
oof = [cross_val_predict(classifier(), x[dev], y[dev], cv=5,
                         method="predict_proba")[:, 1] for x in (rna, prot)]
stack = LogisticRegression().fit(np.column_stack(oof), y[dev])
scores["late (stacked)"] = stack.predict_proba(np.column_stack(
    [scores["RNA only"], scores["protein only"]]))[:, 1]

auc = {k: roc_auc_score(y[test], v) for k, v in scores.items()}
for name, value in auc.items():
    print(f"{name:26} AUC {value:.3f}")

# Paired bootstrap over donors: late fusion against the best single assay.
best_single = max(("RNA only", "protein only"), key=auc.get)
truth = y[test]
diffs = []
for _ in range(2000):
    i = rng.integers(0, truth.size, truth.size)          # resample donors
    if truth[i].min() == truth[i].max():
        continue
    diffs.append(roc_auc_score(truth[i], scores["late (stacked)"][i])
                 - roc_auc_score(truth[i], scores[best_single][i]))
low, high = np.percentile(diffs, [2.5, 97.5])
gain = auc["late (stacked)"] - auc[best_single]
print(f"late minus {best_single}: {gain:+.3f} "
      f"(95% interval {low:+.3f} to {high:+.3f})")
assert auc["late (stacked)"] > auc[best_single] and low < gain < high

# Which assay does each joint factor describe? Variance explained per view.
z = StandardScaler().fit_transform(both[dev])
pca = PCA(4).fit(z)
factors = pca.transform(z)
views = {"RNA": slice(0, 400), "protein": slice(400, 430)}
print("factor  " + "  ".join(f"R2 {v:7}" for v in views))
for k in range(4):
    part = np.outer(factors[:, k], pca.components_[k])
    r2 = [(part[:, c] ** 2).sum() / (z[:, c] ** 2).sum()
          for c in views.values()]
    print(f"{k + 1:6}  " + "  ".join(f"{value:10.3f}" for value in r2))
