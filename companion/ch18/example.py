import numpy as np

# Arbitrary unitless fields, unrelated to clinical settings.
a = np.array([[0., 0., 1.], [0., 1., 1.]])
b = np.fliplr(a)


def curve(field):
    return [(field >= t).mean() for t in (.25, .5, .75)]


print(curve(a), curve(b))
print("left edge", a[:, 0].mean(), b[:, 0].mean())
assert curve(a) == curve(b)
assert not np.array_equal(a, b)
