"""Check the assumptions with controlled changes to synthetic inputs."""
from dataclasses import replace
from math import isclose, sqrt


def rejects(reason, function, *args):
    try:
        function(*args)
    except ValueError as exc:
        assert str(exc) == reason
    else:
        raise AssertionError(f"expected {reason}")


rejects("no response", collect, [])
rejects("incomplete or excess results", collect, [first])
rejects("search changed", collect, [first, replace(second, run="demo-v2")])
rejects("gap or overlap", collect, [first, replace(second, start=4)])
bad = replace(second, ids=("R1", "R5", "R6"))
rejects("duplicate report ID", collect, [first, bad])
rejects("unreconciled reports", screen, report_ids, {"R1": rows["R1"]})
for field, value, message in [
    ("policy", 101, "invalid events"),
    ("randomized", None, "unresolved design"),
    ("days", None, "unresolved horizon"),
    ("policy", 9, "conflicting counts"),
]:
    changed = dict(rows, R2=replace(rows["R2"], **{field: value}))
    rejects(message, screen, report_ids, changed)

assert screen(report_ids[::-1], rows) == (trials, excluded, links)
more = dict(rows, R7=rows["R3"])
assert screen(report_ids + ("R7",), more)[0] == trials
assert isclose(by_trial, 2 / 3) and by_report == -2

# Proportion scale first. Counts are out of 100 in each independent arm.
ps = [v / 100 for r in trials.values() for v in (r.policy, r.usual)]
se = sqrt(sum(p * (1 - p) / 100 for p in ps)) / len(trials)
bounds = [by_trial + z * 100 * se for z in (-1.96, 1.96)]
print("SE in points", round(100 * se, 3))
print("approximate interval", [round(x, 2) for x in bounds])
