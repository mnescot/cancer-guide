assert retrieve(dict(case, marker=None), records) is None
assert retrieve(dict(case, marker="M2"), records) == []
print("Incomplete context and empty retrieval distinguished")
