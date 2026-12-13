import numpy as np
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(47)
days = np.repeat(np.arange(180), 12)
late = days >= 120
use = rng.poisson(1.3, days.size)
latent = rng.normal(size=days.size)
logit = -2.8 + .55*use + 1.4*latent + .6*late
y = rng.binomial(1, 1 / (1 + np.exp(-logit)))
missing = rng.random(days.size) < .1 + .25*late
X = np.c_[use, np.where(missing, np.nan, latent)]
train = days < 111
model = make_pipeline(SimpleImputer(add_indicator=True),
                      StandardScaler(), LogisticRegression())
model.fit(X[train], y[train])
p = model.predict_proba(X[late])[:, 1]
print("Brier", round(float(np.mean((p-y[late])**2)), 4))
assert days[late].min() - days[train].max() > 9
