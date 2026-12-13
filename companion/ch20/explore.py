changed = [row for row in cases if review(*row) is None
           and review(*map(bool, row)) is False]
print(len(changed))
assert len(changed) == results.count(None)
