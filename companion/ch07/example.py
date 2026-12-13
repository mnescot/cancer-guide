from math import isfinite

# Each row is (time, what ended follow-up).
# R is relapse, D is death first, C is censoring.
rows = [(1, "D"), (2, "R"), (2, "C"), (3, "R"), (4, "C")]


def estimate(rows):
    """Yield (time, at risk, event-free survival, relapse, death) per time."""
    if any(not isfinite(t) or t < 0 or k not in {"R", "D", "C"}
           for t, k in rows):
        raise ValueError("unexpected time or event")
    s, r, d = 1., 0., 0.
    for t in sorted({time for time, _ in rows}):
        n = sum(time >= t for time, _ in rows)       # the risk set
        events = [kind for time, kind in rows if time == t]
        a, b = events.count("R"), events.count("D")
        r += s * a / n          # relapse needs survival to just before t
        d += s * b / n
        s *= 1 - (a + b) / n    # either event ends event-free survival
        assert abs(s + r + d - 1) < 1e-10
        yield t, n, round(s, 3), round(r, 3), round(d, 3)


print(list(estimate(rows))[-1])
