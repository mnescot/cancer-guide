import numpy as np
from sklearn.model_selection import GroupKFold, KFold
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import cross_val_score

rng = np.random.default_rng(42)
person = np.repeat(np.arange(80), 4)
X = rng.normal(size=(80, 6))[person]
y = rng.integers(0, 2, size=80)[person]


def accuracy(cv):
    model = KNeighborsClassifier(n_neighbors=1)
    groups = person if isinstance(cv, GroupKFold) else None
    scores = cross_val_score(model, X, y, groups=groups, cv=cv)
    return round(float(scores.mean()), 3)


naive = accuracy(KFold(4, shuffle=True, random_state=3))
grouped = accuracy(GroupKFold(4))
print(naive, grouped)
assert naive > grouped + 0.2
