import numpy as np

# Fictional burden scale, 0 to 10. Higher means worse.
before = np.array([4, 5, 6, 7, 8])
after = np.array([3., 4., 5., np.nan, np.nan])
observed = np.isfinite(after)


def change(fill):
    completed = np.where(observed, after, fill)
    return float(np.mean(completed - before))


print("paired", (after[observed] - before[observed]).mean())
print("bounds", change(0), change(10))
assert change(0) < 0 < change(10)
