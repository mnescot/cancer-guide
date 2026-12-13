# A prognostic marker is not a predictive marker: the trial question is the
# BETWEEN-ARM contrast at each marker level, and its uncertainty.
from math import sqrt

# response fractions, 100 participants per cell
RESP = {("pos", "new"): .70, ("pos", "cmp"): .65,
        ("neg", "new"): .40, ("neg", "cmp"): .25}
N = 100


def benefit(level):
    """Absolute improvement of the new strategy over the comparator."""
    return RESP[(level, "new")] - RESP[(level, "cmp")]


def interaction():
    """Difference in benefit between marker-positive and marker-negative."""
    return benefit("pos") - benefit("neg")


def interaction_se():
    """Standard error of the interaction from binomial cell variances."""
    return sqrt(sum(p * (1 - p) / N for p in RESP.values()))


est, se = interaction(), interaction_se()
print(f"benefit pos {benefit('pos'):+.2f}  neg {benefit('neg'):+.2f}")
print(f"interaction {est:+.2f}  se {se:.3f}  "
      f"95% CI [{est - 1.96 * se:+.3f}, {est + 1.96 * se:+.3f}]")

# The marker-positive group has the higher treated response but the SMALLER
# incremental benefit; a responder model fit on the new arm alone would pick it.
assert benefit("pos") < benefit("neg")
assert round(se ** 2, 5) == 0.00865
assert round(est, 2) == -0.10
