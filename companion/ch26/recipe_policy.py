# Reconstruct disagreement and measure sensitivity to the handling of ties.
def queue(scores, slots=3, tie=None):
    s = scores.reshape(-1, 12)
    if tie is None:
        tie = np.broadcast_to(np.arange(12), s.shape)
    order = np.lexsort((tie, -s), axis=1)
    selected = np.zeros(s.shape, dtype=bool)
    np.put_along_axis(selected, order[:, :slots], True, axis=1)
    assert np.all(selected.sum(axis=1) == slots)
    return selected


def partition(a, b, outcome):
    groups = {"both": a & b, "candidate only": a & ~b,
              "baseline only": b & ~a, "neither": ~a & ~b}
    assert np.all(np.stack(list(groups.values())).sum(0) == 1)
    return {k: (int(g.sum()), int(outcome[g].sum())) for k, g in groups.items()}


outcome = y[late].reshape(-1, 12)
tab = partition(queue(p), queue(use[late]), outcome)
print("group: (people, recorded events)", tab)
assert tab["candidate only"][1] - tab["baseline only"][1] == 29
tie_rng = np.random.default_rng(26)
diff = []
for _ in range(2000):
    tie = tie_rng.random(outcome.shape)
    candidate = queue(p, tie=tie)
    reference = queue(use[late], tie=tie)
    diff.append(outcome[candidate].sum() - outcome[reference].sum())
print("5th, median and 95th percentiles over shared random tie orders")
print(np.quantile(diff, [.05, .5, .95]))

# Ask how many unrecorded events could erase the comparison.
b_size, b_events = tab["baseline only"]
margin = tab["candidate only"][1] - b_events
available = b_size - b_events
print("baseline-only apparent negatives", available, "required for tie", margin)
assert available > margin > 0
