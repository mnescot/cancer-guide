import numpy as np

donor = np.repeat(["A", "B", "C"], [100, 10, 10])
state = np.r_[np.ones(90), np.zeros(10),
              np.ones(2), np.zeros(8), np.zeros(10)]
by_donor = {d: float(state[donor == d].mean())
            for d in np.unique(donor)}
pooled = state.mean()
equal = np.mean(list(by_donor.values()))
print(round(pooled, 3), round(equal, 3))
assert pooled > .75 and equal < .4
