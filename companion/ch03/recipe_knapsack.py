# Allocate a fixed number of minutes when calls differ in length.
def greedy(gains, minutes, budget):
    """Take opportunities in order of gain while they still fit."""
    chosen, left = [], budget
    for i in sorted(range(len(gains)), key=gains.__getitem__, reverse=True):
        if minutes[i] <= left:
            chosen.append(i)
            left -= minutes[i]
    return sorted(chosen), sum(gains[i] for i in chosen)


def best_plan(gains, minutes, budget, step=10):
    """Exact answer by dynamic programming over a clock with `step` minutes."""
    slots = budget // step
    need = [-(-m // step) for m in minutes]          # round each call up
    # table[i][m]: best total gain from the first i calls using m slots.
    table = [[0] * (slots + 1) for _ in range(len(gains) + 1)]
    for i, (gain, d) in enumerate(zip(gains, need), start=1):
        for m in range(slots + 1):
            skip = table[i - 1][m]
            take = gain + table[i - 1][m - d] if d <= m else -1
            table[i][m] = max(skip, take)
    chosen, m = [], slots                            # walk back to recover it
    for i in range(len(gains), 0, -1):
        if table[i][m] != table[i - 1][m]:
            chosen.append(i - 1)
            m -= need[i - 1]
    return sorted(chosen), table[-1][-1]


gains, minutes = [9, 8, 6], [30, 20, 20]
print("greedy:", greedy(gains, minutes, 40))
print("exact: ", best_plan(gains, minutes, 40))
assert greedy(gains, minutes, 40) == ([0], 9)
assert best_plan(gains, minutes, 40) == ([1, 2], 14)
# With equal durations the two methods must agree (the exchange argument).
assert greedy(gains, [20] * 3, 40)[1] == best_plan(gains, [20] * 3, 40)[1]
