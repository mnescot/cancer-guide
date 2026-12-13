import numpy as np

# Synthetic panel calls. NaN means unmeasured.
calls = np.array([[1, np.nan], [0, np.nan], [0, 1], [1, 0]])
covered = np.isfinite(calls)
count = covered.sum(axis=0)
positive = np.nansum(calls, axis=0)
rate = np.divide(positive, count,
                 out=np.full(len(count), np.nan),
                 where=count > 0)
naive = np.nan_to_num(calls).mean(axis=0)
print(count, rate, naive)
assert np.allclose(rate, [.5, .5])
