without = average([90, 9, 0])
print("difference", (without - people).round(3))
assert np.linalg.norm(without - people) < .02
