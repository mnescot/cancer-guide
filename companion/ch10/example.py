import numpy as np


def pool(h, scores):
    if h.ndim != 2 or not h.size or scores.shape != (len(h),):
        raise ValueError("check bag and scores")
    if not np.isfinite(scores).all() or not np.isfinite(h).all():
        raise ValueError("nonfinite tile data")
    a = np.exp(scores - np.max(scores))
    a /= a.sum()
    return a @ h, a


h = np.array([[1., 0.], [0., 1.]])
s = np.array([0., 1.])
z, weights = pool(h, s)
print(z.round(3), weights.round(3))
assert np.allclose(pool(h[::-1], s[::-1])[0], z)
