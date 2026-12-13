try:
    estimate(start, date(2025, 1, 6), 12)
except ValueError:
    print("over budget")
else:
    raise AssertionError("budget bypassed")
mid = date(2025, 1, 3)
assert estimate(start, mid, 12) + estimate(mid, stop, 12) == 12
