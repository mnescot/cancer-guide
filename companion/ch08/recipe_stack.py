# Fit two disjoint feature blocks and a leakage-aware logistic stack.
import numpy as np
from sklearn.model_selection import cross_val_predict
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score

rng = np.random.default_rng(58)
rna, protein = rng.normal(size=(2, 300, 12))
y = (rna[:, 0] + protein[:, 1] + rng.normal(size=300) > 0)
oof, held = [], []
for block in (rna, protein):
    m = make_pipeline(StandardScaler(), LogisticRegression())
    pred = cross_val_predict(m, block[:200], y[:200], cv=5,
                             method="predict_proba")
    oof.append(pred[:, 1])
    m.fit(block[:200], y[:200])
    held.append(m.predict_proba(block[200:])[:, 1])
stack = LogisticRegression().fit(np.column_stack(oof), y[:200])
combined = stack.predict_proba(np.column_stack(held))[:, 1]
aucs = [roc_auc_score(y[200:], s) for s in held + [combined]]
print(np.round(aucs, 3))
assert np.shape(oof) == (2, 200) and combined.size == 100
