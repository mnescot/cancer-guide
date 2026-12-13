# Kaplan-Meier with Greenwood standard errors, and a log-rank test.
from math import sqrt


def kaplan_meier(times, events):
    """Return [(time, at risk, events, survival, standard error), ...]."""
    survival, greenwood, table = 1.0, 0.0, []
    for t in sorted({u for u, e in zip(times, events) if e}):
        n = sum(u >= t for u in times)
        d = sum(e for u, e in zip(times, events) if u == t)
        survival *= 1 - d / n
        greenwood += d / (n * (n - d))
        table.append((t, n, d, survival, survival * sqrt(greenwood)))
    return table


def logrank(times, events, group):
    """Chi-square statistic (1 degree of freedom) comparing two groups."""
    excess = variance = 0.0
    for t in sorted({u for u, e in zip(times, events) if e}):
        at_risk = [g for u, g in zip(times, group) if u >= t]
        n, n1 = len(at_risk), sum(at_risk)
        d = sum(e for u, e in zip(times, events) if u == t)
        d1 = sum(e for u, e, g in zip(times, events, group) if u == t and g)
        excess += d1 - d * n1 / n                  # observed minus expected
        if n > 1:
            variance += d * (n1 / n) * (1 - n1 / n) * (n - d) / (n - 1)
    return excess ** 2 / variance


# Ten people: two relapse at month 1, three leave between months 1 and 2,
# one relapses at month 2, four are still being followed at month 3.
months = [1, 1, 1.5, 1.5, 1.5, 2, 3, 3, 3, 3]
relapse = [1, 1, 0, 0, 0, 1, 0, 0, 0, 0]
for t, n, d, s, se in kaplan_meier(months, relapse):
    print(f"month {t}: {d} of {n} relapse, S = {s:.2f} (SE {se:.3f})")
last = kaplan_meier(months, relapse)[-1]
assert abs(last[3] - 0.64) < 1e-12 and round(last[4], 3) == 0.175
print("naive fraction relapsed:", sum(relapse) / len(relapse),
      " Kaplan-Meier:", round(1 - last[3], 2))

# Two arms of six: does arm 1 relapse sooner than chance would explain?
arm_months = [2, 3, 3, 5, 8, 9, 4, 6, 9, 10, 12, 12]
arm_events = [1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 0, 0]
arm = [1] * 6 + [0] * 6
chi2 = logrank(arm_months, arm_events, arm)
print("log-rank chi-square:", round(chi2, 2), "(3.84 needed for p < 0.05)")
assert round(chi2, 2) == 3.6     # five events against two is not enough
