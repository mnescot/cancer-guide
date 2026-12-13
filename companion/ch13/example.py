# candidate, family, score, previously reviewed label
rows = [("a", "X", .99, 1), ("b", "X", .98, 1),
        ("c", "X", .95, 1), ("d", "Y", .92, 0),
        ("e", "Z", .84, 1), ("f", "W", .7, 0)]


def shortlist(rows, unique):
    out, seen = [], set()
    for row in sorted(rows, key=lambda x: -x[2]):
        if unique and row[1] in seen:
            continue
        out.append(row)
        seen.add(row[1])
    return out[:3]


for unique in (False, True):
    top = shortlist(rows, unique)
    print([x[0] for x in top], sum(x[3] for x in top))
assert len({x[1] for x in shortlist(rows, True)}) == 3
