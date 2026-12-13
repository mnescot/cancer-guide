# Mutational signature fitting on a toy catalog, and why counts matter.
import numpy as np
from scipy.optimize import nnls

classes = ["C>A", "C>G", "C>T", "T>A", "T>C", "T>G"]
# Three invented signatures over six substitution classes (columns sum to
# one). Real catalogs use 96 classes; these are for teaching only.
signatures = np.array([[0.05, 0.60, 0.10],
                       [0.05, 0.10, 0.30],
                       [0.70, 0.10, 0.25],
                       [0.05, 0.10, 0.05],
                       [0.10, 0.05, 0.25],
                       [0.05, 0.05, 0.05]])
names = ["aging-like", "smoking-like", "third process"]
true_exposure = np.array([0.6, 0.3, 0.1])
assert np.allclose(signatures.sum(axis=0), 1)


def fit(counts):
    """Non-negative least squares fit, rescaled to proportions."""
    weights, _ = nnls(signatures, counts / counts.sum())
    return weights / weights.sum()


def repeat_sequencing(total, rng, repeats=500):
    """Fit many tumors with the same true exposures and `total` mutations."""
    fits = [fit(rng.multinomial(total, mixture)) for _ in range(repeats)]
    return np.percentile(fits, [2.5, 97.5], axis=0)


rng = np.random.default_rng(96)
mixture = signatures @ true_exposure          # expected class proportions
widths = {}
for label, total in [("genome", 5000), ("panel", 40)]:
    counts = rng.multinomial(total, mixture)  # one tumor's catalog
    low, high = repeat_sequencing(total, rng)
    widths[label] = high - low
    print(f"{label}: {total} mutations, counts {counts.tolist()}")
    for k, name in enumerate(names):
        print(f"  {name:14} true {true_exposure[k]:.2f}  fitted "
              f"{fit(counts)[k]:.2f}  95% of fits {low[k]:.2f} "
              f"to {high[k]:.2f}")

# With few mutations the same procedure returns a much vaguer answer.
assert np.all(widths["panel"] > 3 * widths["genome"])
