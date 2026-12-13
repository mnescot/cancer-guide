import numpy as np

# Two imaginary risk models, already evaluated out of fold.
scores = np.array([[.1, .3], [.8, np.nan],
                   [np.nan, .6], [np.nan, np.nan]])


def combine(x):
    if np.any((x < 0) | (x > 1)):
        raise ValueError("expected probabilities or NaN")
    n = np.isfinite(x).sum(axis=1)
    return np.divide(np.nansum(x, axis=1), n,
                     where=n > 0, out=np.full(len(x), np.nan))


p = combine(scores)
print(p, "coverage", np.isfinite(p).mean())
assert np.isnan(p[-1])
