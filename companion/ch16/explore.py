assert curve(a[:, 0]) != curve(b[:, 0])
c = np.flipud(a)
assert curve(a[:, 0]) == curve(c[:, 0])
print("unchanged left margin", curve(c[:, 0]))
