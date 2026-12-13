# Measure re-identification risk with k-anonymity, then release a noisy count.
from collections import Counter

import numpy as np

rng = np.random.default_rng(2600)
n = 2000
age = rng.integers(18, 90, n)                 # age in years
sex = rng.choice(["F", "M"], n)
area = rng.choice([f"{z:03}" for z in range(100, 140)], n)   # 40 areas
year = rng.integers(2015, 2025, n)            # year of diagnosis


def class_sizes(*columns):
    """Size of the group that shares each person's quasi-identifiers."""
    keys = list(zip(*columns))
    counts = Counter(keys)
    return np.array([counts[key] for key in keys])


def report(label, sizes):
    print(f"{label:22} k={sizes.min():2}  unique={np.mean(sizes == 1):.3f}"
          f"  in groups under 5: {np.mean(sizes < 5):.3f}")
    return int(sizes.min())


raw_k = report("exact values", class_sizes(age, sex, area, year))
# Generalize: ten-year age bands, five-year periods, first two area digits.
band = age // 10 * 10
period = year // 5 * 5
region = np.array([a[:2] for a in area])
coarse = class_sizes(band, sex, region, period)
coarse_k = report("generalized", coarse)
# Suppress the people who still sit in groups smaller than five.
kept = coarse >= 5
print("suppressed", int((~kept).sum()), "of", n, "records;",
      "k after suppression =", int(coarse[kept].min()))
assert raw_k == 1 and coarse[kept].min() >= 5


def laplace_count(true_count, epsilon, size=None):
    """Counting query with sensitivity 1: add Laplace(1/epsilon) noise."""
    return true_count + rng.laplace(scale=1 / epsilon, size=size)


true_count = int(np.sum((band == 30) & (region == "13")))
for epsilon in (1.0, 0.25):
    draws = laplace_count(true_count, epsilon, size=100_000)
    print(f"epsilon={epsilon:<4} true={true_count} scale={1/epsilon:.0f}"
          f" simulated sd={draws.std():.2f} theory={np.sqrt(2)/epsilon:.2f}"
          f" one release={draws[0]:.1f}")
    assert abs(draws.std() - np.sqrt(2) / epsilon) < 0.1
# Four releases at epsilon 0.25 each cost at most 1.0 by basic composition.
print("total epsilon for four releases:", 4 * 0.25)
