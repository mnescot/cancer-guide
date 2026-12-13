base = sum(r[3] for r in rows) / len(rows)
for u in (False, True):
    print(sum(r[3] for r in shortlist(rows, u)) / 3 / base)
assert base == 4 / 6
