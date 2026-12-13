def status(expected, received, ages, events):
    if expected <= 0 or received != expected:
        return "inspect feed"
    if len(ages) != received or len(events) != received:
        return "inspect join"
    mature = [e for age, e in zip(ages, events) if age >= 9]
    if not mature:
        return "pending"
    if any(e is None for e in mature):
        return "incomplete outcomes"
    return sum(mature) / len(mature)


print(status(3, 3, [9, 8, 10], [1, None, 0]))
assert status(3, 0, [], []) == "inspect feed"
assert status(1, 1, [7], [None]) == "pending"
