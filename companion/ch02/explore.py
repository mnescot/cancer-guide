rows.reverse()
assert snapshot(6) == {"x": 7.0}
assert snapshot(9) == {"x": 8.0}
print(snapshot(9))
