import numpy as np

a = np.zeros((8, 8, 8), dtype=bool)
a[2:6, 2:6, 2:6] = True
spacing = np.array([5., .7, .7])  # z, y, x in mm


def shift(axis):
    b = np.roll(a, 1, axis=axis)
    dice = 2 * (a & b).sum() / (a.sum() + b.sum())
    delta = np.argwhere(b).mean(0) - np.argwhere(a).mean(0)
    return float(dice), round(float(np.linalg.norm(
        delta * spacing)), 2)


print(shift(0), shift(2))
assert shift(0) == (.75, 5.) and shift(2) == (.75, .7)
