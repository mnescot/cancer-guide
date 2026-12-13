from math import isfinite

# R is relapse, D is death first, C is censoring.
rows = [(1, "D"), (2, "R"), (2, "C"), (3, "R"), (4, "C")]


def estimate(rows):
    if any(not isfinite(t) or t < 0 or k not in {"R", "D", "C"}
           for t, k in rows):
        raise ValueError("unexpected time or event")
    s, r, d = 1., 0., 0.
    for t in sorted({time for time, _ in rows}):
        n = sum(time >= t for time, _ in rows)
        events = [kind for time, kind in rows if time == t]
        a, b = events.count("R"), events.count("D")
        r += s * a / n
        d += s * b / n
        s *= 1 - (a + b) / n
        assert abs(s + r + d - 1) < 1e-10
        yield t, n, round(s, 3), round(r, 3), round(d, 3)


print(list(estimate(rows))[-1])
