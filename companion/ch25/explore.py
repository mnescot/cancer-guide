assert status(1, 1, [9], [None]) == "incomplete outcomes"
assert status(1, 1, [9], [0]) == 0
assert status(0, 0, [], []) == "inspect feed"
print("three states preserved")
