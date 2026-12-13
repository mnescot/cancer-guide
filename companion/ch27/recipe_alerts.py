# Rehearse an alert rule before trusting it: false alarms and detection delay.
import numpy as np

rng = np.random.default_rng(2027)
print("P(at least one of 20 alerts in a stable week) =",
      round(1 - 0.95**20, 3))


def limit(p, n, z=3.0, design_effect=1.0):
    """Upper control limit for an event count: mean + z standard deviations."""
    return n * p + z * np.sqrt(n * p * (1 - p) * design_effect)


def weekly_counts(p, weeks, clusters=40, size=5, icc=0.0):
    """Event counts for weeks of `clusters` groups of `size` episodes.

    With icc > 0, episodes in a cluster (one patient, one ward) share a
    risk drawn from a beta distribution, so their outcomes are correlated.
    """
    if icc == 0:
        return rng.binomial(clusters * size, p, weeks)
    total = 1 / icc - 1                       # beta parameters a + b
    risk = rng.beta(p * total, (1 - p) * total, (weeks, clusters))
    return rng.binomial(size, risk).sum(axis=1)


p0, n = 0.20, 200
sd_independent = np.sqrt(n * p0 * (1 - p0))
sd_clustered = np.sqrt(n * p0 * (1 - p0) * (1 + (5 - 1) * 0.10))
print("standard deviation: independent", round(sd_independent, 2),
      "clustered", round(sd_clustered, 2))
stable = weekly_counts(p0, 100_000, icc=0.10)
assert abs(stable.std() - sd_clustered) < 0.1

naive, adjusted = limit(p0, n, z=2), limit(p0, n, z=2, design_effect=1.4)
for label, threshold in (("naive", naive), ("adjusted", adjusted)):
    false_alarm = np.mean(stable > threshold)
    print(f"{label:8} limit {threshold:5.1f}  false alarms in "
          f"{false_alarm:.3f} of stable weeks, one per "
          f"{1 / false_alarm:.0f} weeks")

# How long until the adjusted rule notices a real rise from 20% to 26%?
runs = weekly_counts(0.26, 20_000 * 12, icc=0.10).reshape(20_000, 12)
first = np.argmax(runs > adjusted, axis=1) + 1          # week of first alert
detected = (runs > adjusted).any(axis=1)
print("rise to 26%: detected within 4 weeks",
      round(float(np.mean(detected & (first <= 4))), 3),
      "median delay", int(np.median(first[detected])), "weeks")
