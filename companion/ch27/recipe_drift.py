# Separate a change in case mix from a change within services.
import numpy as np


def overall(mix, rates):
    """Crude event rate: service-specific rates weighted by case mix."""
    return float(np.dot(mix, rates))


def decompose(old_mix, old_rates, new_mix, new_rates):
    """Split a change in the crude rate into case mix and the remainder."""
    before = overall(old_mix, old_rates)
    standardized = overall(new_mix, old_rates)   # old rates, new patients
    after = overall(new_mix, new_rates)
    return {"before": before, "expected from mix": standardized,
            "after": after, "case mix": standardized - before,
            "unexplained": after - standardized}


q1_mix, q1_rates = [0.8, 0.2], [0.10, 0.30]      # low-risk, high-risk service
q2 = decompose(q1_mix, q1_rates, [0.5, 0.5], [0.10, 0.30])
q3 = decompose(q1_mix, q1_rates, [0.5, 0.5], [0.10, 0.40])
for name, result in (("mix only", q2), ("mix and capture", q3)):
    print(name, {k: round(v, 3) for k, v in result.items()})
assert np.isclose(q2["case mix"], 0.06) and np.isclose(q2["unexplained"], 0)
assert np.isclose(q3["after"], 0.25) and np.isclose(q3["unexplained"], 0.05)


def psi(reference, current, edges):
    """Population stability index between two samples of a score."""
    a = np.histogram(reference, edges)[0] / len(reference)
    b = np.histogram(current, edges)[0] / len(current)
    a, b = np.clip(a, 1e-4, None), np.clip(b, 1e-4, None)
    return float(np.sum((b - a) * np.log(b / a)))


rng = np.random.default_rng(27)
edges = np.linspace(0, 1, 11)
reference = rng.beta(2, 8, 5000)                 # scores at validation
same = rng.beta(2, 8, 500)                       # a stable week
shifted = rng.beta(2.5, 7.5, 500)                # a week with sicker patients
print("PSI stable week", round(psi(reference, same, edges), 3),
      "shifted week", round(psi(reference, shifted, edges), 3))
assert psi(reference, shifted, edges) > 0.1 > psi(reference, same, edges)
