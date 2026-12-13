# Decision curve for a risk score: model, refer everyone, refer no one.
import numpy as np

rng = np.random.default_rng(6)
people = 20_000
marker = rng.normal(size=people)
risk = 1 / (1 + np.exp(-(-4.9 + 1.5 * marker)))   # the model's probability
cancer = rng.binomial(1, risk)                    # calibrated by construction
prevalence = cancer.mean()


def operating_point(threshold):
    """Counts and rates when everyone at or above the threshold is referred."""
    flagged = risk >= threshold
    tp = int((flagged & (cancer == 1)).sum())
    fp = int((flagged & (cancer == 0)).sum())
    return tp, fp


def net_benefit(tp, fp, threshold):
    """True positives minus false positives at the exchange rate t/(1-t)."""
    return (tp - fp * threshold / (1 - threshold)) / people


everyone = (int(cancer.sum()), int((cancer == 0).sum()))
print(f"prevalence {prevalence:.4f}")
print("  t   referred   TP    FP    PPV   model     all")
for t in (0.01, 0.02, 0.05, 0.10, 0.20):
    tp, fp = operating_point(t)
    print(f"{t:.2f}  {tp + fp:8}  {tp:3}  {fp:4}  {tp / (tp + fp):.3f}"
          f"  {net_benefit(tp, fp, t):+.4f}  {net_benefit(*everyone, t):+.4f}")

# Referring everyone has zero net benefit when the threshold equals prevalence.
assert abs(net_benefit(*everyone, prevalence)) < 1e-12
# A calibrated model is never worse than either default policy (up to noise).
for t in (0.02, 0.05, 0.10, 0.20):
    best_default = max(0.0, net_benefit(*everyone, t))
    assert net_benefit(*operating_point(t), t) > best_default - 5e-4


def shift_prior(p, sampled, population):
    """Move a probability from a sample's prevalence to a population's."""
    odds = p / (1 - p) * (population / (1 - population)) \
        / (sampled / (1 - sampled))
    return odds / (1 + odds)


print("case-control 0.80 at 1% prevalence:", round(shift_prior(.8, .5, .01), 3))
assert round(shift_prior(.8, .5, .01), 3) == 0.039
