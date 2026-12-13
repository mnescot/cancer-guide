rows.reverse()
assert snapshot(6) == {"x": 7.0}
assert snapshot(9) == {"x": 8.0}
print(snapshot(9))

# Revised date makes the old result ineligible at hour 8.
rows.extend([("z", 1, 2, 4.0, 1), ("z", 9, 7, 5.0, 2)])
assert snapshot(6)["z"] == 4.0
assert "z" not in snapshot(8)
assert snapshot(9)["z"] == 5.0
