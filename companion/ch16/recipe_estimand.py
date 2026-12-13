# Intercurrent events change the estimand, not just the analysis.
# A trial assigns 100 participants to each of two strategies. By a scheduled
# assessment, some have discontinued before a response could be measured.
ARMS = {
    "new":        {"n": 100, "discontinued": 20, "responders": 40},
    "comparator": {"n": 100, "discontinued": 5,  "responders": 43},
}


def complete_case(arm):
    """Response among those still evaluable at the scheduled assessment."""
    evaluable = arm["n"] - arm["discontinued"]
    return arm["responders"] / evaluable


def composite_failure(arm):
    """Discontinuation before assessment is counted as a non-response."""
    return arm["responders"] / arm["n"]


def policy_bounds(arm):
    """Treatment-policy response if post-discontinuation outcomes are missing:
    every discontinuer could have responded, or none could."""
    low = arm["responders"] / arm["n"]
    high = (arm["responders"] + arm["discontinued"]) / arm["n"]
    return low, high


for name, arm in ARMS.items():
    print(f"{name:11s} complete-case {complete_case(arm):.3f}  "
          f"composite {composite_failure(arm):.3f}  "
          f"policy bounds {policy_bounds(arm)}")

# Complete-case favors the new strategy; the composite estimand reverses it.
assert complete_case(ARMS["new"]) > complete_case(ARMS["comparator"])
assert composite_failure(ARMS["new"]) < composite_failure(ARMS["comparator"])
assert policy_bounds(ARMS["new"]) == (0.40, 0.60)
assert policy_bounds(ARMS["comparator"]) == (0.43, 0.48)
