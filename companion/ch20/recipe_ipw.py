# Confounding, standardization and inverse-probability weighting on a two-
# stratum observational comparison. Strategy A was used mostly in the lower-risk
# stratum, B mostly in the higher one, so the crude comparison is confounded.
STRATA = {                      # events / treated in each stratum
    "lower":  {"A": (8, 80),  "B": (1, 20)},
    "higher": {"A": (10, 20), "B": (32, 80)},
}
TARGET = {"lower": 0.5, "higher": 0.5}      # a 50/50 reference population


def crude_risk(strategy):
    """Pooled event risk, ignoring stratum: the confounded number."""
    events = sum(STRATA[s][strategy][0] for s in STRATA)
    treated = sum(STRATA[s][strategy][1] for s in STRATA)
    return events / treated


def stratum_risk(strategy, s):
    events, treated = STRATA[s][strategy]
    return events / treated


def standardized_risk(strategy, target=TARGET):
    """Average the stratum-specific risks over the TARGET population mix."""
    return sum(target[s] * stratum_risk(strategy, s) for s in STRATA)


def ipw_weights(strategy):
    """For each treated person, 1 / P(their treatment | stratum). Equalizing the
    weighted stratum sizes reproduces standardization to a 50/50 population."""
    weights = {}
    for s in STRATA:
        treated_here = STRATA[s][strategy][1]
        total_here = STRATA[s]["A"][1] + STRATA[s]["B"][1]
        propensity = treated_here / total_here
        weights[s] = 1 / propensity
    return weights


def effective_sample_size(strategy):
    """(sum w)^2 / sum(w^2): independent information in a weighted group."""
    counts = {s: STRATA[s][strategy][1] for s in STRATA}
    w = ipw_weights(strategy)
    total = sum(counts[s] * w[s] for s in STRATA)
    total_sq = sum(counts[s] * w[s] ** 2 for s in STRATA)
    return total ** 2 / total_sq


print(f"crude:        A {crude_risk('A'):.3f}  B {crude_risk('B'):.3f}")
print(f"standardized: A {standardized_risk('A'):.3f}  "
      f"B {standardized_risk('B'):.3f}")
print(f"A weights {ipw_weights('A')}  "
      f"effective n {effective_sample_size('A'):.0f}")

# The crude comparison favors A; within every stratum and after standardizing,
# B has the lower risk. Simpson's reversal from confounding by indication.
assert round(crude_risk("A"), 2) == 0.18 and round(crude_risk("B"), 2) == 0.33
assert standardized_risk("A") == 0.30 and standardized_risk("B") == 0.225
assert ipw_weights("A") == {"lower": 1.25, "higher": 5.0}
assert round(effective_sample_size("A")) == 64
