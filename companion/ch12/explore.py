idx = [0, 0, 0, 0, 1]
repeat, _ = pool(h[idx], s[idx])
print(repeat.round(3))
assert repeat[0] > repeat[1]
