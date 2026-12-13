# Random versus scaffold-grouped validation on synthetic fingerprints.
# Each "scaffold family" shares a core; members differ in decorations.
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import GroupKFold, KFold

rng = np.random.default_rng(15)
N_FAMILIES, PER_FAMILY, N_BITS, CORE = 40, 15, 128, 20
PHARMACOPHORE = [3, 17, 42]        # decoration bits that truly raise activity

families = np.repeat(np.arange(N_FAMILIES), PER_FAMILY)
X = np.zeros((len(families), N_BITS), dtype=int)
family_effect = rng.normal(0, 2.0, N_FAMILIES)   # some series are "hot"
for f in range(N_FAMILIES):
    core = rng.choice(N_BITS, CORE, replace=False)
    X[np.ix_(families == f, core)] = 1
X |= rng.random(X.shape) < 0.06                  # per-molecule decorations
X[:, PHARMACOPHORE] = rng.random((len(X), 3)) < 0.4
signal = 1.5 * (X[:, PHARMACOPHORE].sum(axis=1) - 1.2)
y = (rng.random(len(X)) <
     1 / (1 + np.exp(-(family_effect[families] + signal)))).astype(int)


def nearest_similarity(train, test):
    """Tanimoto similarity of each test row to its closest training row."""
    both = test @ train.T
    either = test.sum(1)[:, None] + train.sum(1)[None, :] - both
    return (both / either).max(axis=1)


def evaluate(splitter, groups=None):
    """Pooled out-of-fold AUC and mean nearest-training similarity."""
    scores, nearest = np.zeros(len(y)), np.zeros(len(y))
    for train, test in splitter.split(X, y, groups):
        model = RandomForestClassifier(200, random_state=0)
        model.fit(X[train], y[train])
        scores[test] = model.predict_proba(X[test])[:, 1]
        nearest[test] = nearest_similarity(X[train], X[test])
    return roc_auc_score(y, scores), nearest.mean()


random_auc, random_sim = evaluate(KFold(5, shuffle=True, random_state=0))
scaffold_auc, scaffold_sim = evaluate(GroupKFold(5), groups=families)
print(f"random split:   AUC {random_auc:.2f}, "
      f"nearest training similarity {random_sim:.2f}")
print(f"scaffold split: AUC {scaffold_auc:.2f}, "
      f"nearest training similarity {scaffold_sim:.2f}")
assert random_auc > scaffold_auc + 0.1   # the random split flatters the model
assert random_sim > scaffold_sim + 0.3   # because test molecules have twins
