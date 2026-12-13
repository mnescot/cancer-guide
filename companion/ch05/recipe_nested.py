# Feature selection and tuning: outside the folds, inside them, and nested.
import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import (GridSearchCV, GroupKFold,
                                     cross_val_score)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

gen = np.random.default_rng(5)
n_people, n_genes = 60, 1000
patient = np.repeat(np.arange(n_people), 2)          # two samples each
status = gen.integers(0, 2, n_people)[patient]       # label belongs to person
expr = gen.normal(size=(len(patient), n_genes))
expr[:, :5] += 0.7 * status[:, None]                 # five weakly real genes
outer = GroupKFold(n_splits=5)


def cv_auc(model, data):
    scores = cross_val_score(model, data, status, groups=patient, cv=outer,
                             scoring="roc_auc")
    return round(float(scores.mean()), 3)


classifier = LogisticRegression(C=0.1, max_iter=2000)

# 1. Wrong: choose 20 genes using every label, then cross-validate.
chosen = SelectKBest(f_classif, k=20).fit(expr, status).get_support()
leaky = cv_auc(classifier, expr[:, chosen])

# 2. Right: selection is a pipeline step, refitted on each training fold.
pipe = Pipeline([("scale", StandardScaler()),
                 ("select", SelectKBest(f_classif, k=20)),
                 ("model", LogisticRegression(max_iter=2000))])
honest = cv_auc(pipe.set_params(model__C=0.1), expr)

# 3. Tuning. A flat search reports the best of nine cross-validated
#    scores, measured on the same folds that chose the winner.
grid = {"select__k": [5, 20, 50], "model__C": [0.01, 0.1, 1.0]}
flat = GridSearchCV(pipe, grid, cv=outer, scoring="roc_auc")
flat.fit(expr, status, groups=patient)
tuned = round(float(flat.best_score_), 3)

# 4. Nested: an inner grouped search picks k and C on the training people;
#    the outer fold scores that whole procedure on people it never saw.
outer_scores = []
for train, test in outer.split(expr, status, patient):
    search = GridSearchCV(pipe, grid, cv=GroupKFold(n_splits=3),
                          scoring="roc_auc")
    search.fit(expr[train], status[train], groups=patient[train])
    outer_scores.append(search.score(expr[test], status[test]))
    assert not set(patient[train]) & set(patient[test])
nested = round(float(np.mean(outer_scores)), 3)

print(f"selection outside folds  AUC {leaky}")
print(f"selection inside folds   AUC {honest}")
print(f"best score of flat search {tuned}, nested estimate {nested}")
assert leaky > honest + 0.1 and tuned >= honest
