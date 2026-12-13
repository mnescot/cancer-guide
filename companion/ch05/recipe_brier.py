# Score first relapse using marginal censoring weights.
from math import isclose, isfinite


def contributions(rows, horizon, risk):
    if not rows or not 0 <= risk <= 1:
        raise ValueError("check cohort and probability")
    if not isfinite(horizon) or horizon < 0:
        raise ValueError("check horizon")
    if (horizon, "C") in rows:
        raise ValueError("define observation at the boundary")
    g, before = 1., {}
    for t, n, *_ in estimate(rows):
        if t > horizon:
            break
        before[t] = g
        kinds = [k for u, k in rows if u == t]
        if dropped := kinds.count("C"):
            g *= 1 - dropped / (n - len(kinds) + dropped)
    if g <= 0:
        raise ValueError("no censoring support at horizon")
    return [risk**2 / g if t > horizon else
            0. if k == "C" else
            ((k == "R") - risk)**2 / before[t]
            for t, k in rows]


terms = contributions(rows, 3, .2)
score = sum(terms) / len(rows)
print([round(x, 3) for x in terms], round(score, 3))
assert isclose(score, .34)
