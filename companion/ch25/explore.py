assert status(1, 1, [9], [None]) == "incomplete outcomes"
assert status(1, 1, [9], [0]) == 0
assert status(0, 0, [], []) == "inspect feed"
print("three states preserved")

from collections import Counter


def reconcile(expected, received):
    # Assume one expected row per episode key, after revision resolution.
    a, b = Counter(expected), Counter(received)
    if len(a) != len(expected):
        raise ValueError("duplicate census key")
    return dict(a - b), dict(b - a)


missing, excess = reconcile(["A", "B", "C"], ["A", "B", "B"])
print("missing", missing, "excess", excess)
assert missing == {"C": 1} and excess == {"B": 1}
