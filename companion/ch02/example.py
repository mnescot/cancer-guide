# Hours from a common origin. Last field is the revision.
rows = [
    ("x", 1, 3, 7.0, 1),
    ("x", 1, 9, 8.0, 2),
    ("y", 2, 4, 5.0, 1),
    ("y", 2, 6, None, 2),  # withdrawn
]


def snapshot(t):
    seen = {}
    for key, event, release, value, rev in rows:
        if max(event, release) <= t:
            if (release, rev) > seen.get(key, (-1, -1))[:2]:
                seen[key] = release, rev, value
    return {k: v[2] for k, v in seen.items() if v[2] is not None}


print(snapshot(5), snapshot(8))
assert snapshot(8) == {"x": 7.0}
