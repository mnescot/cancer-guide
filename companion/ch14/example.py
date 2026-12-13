import numpy as np

image = np.array([[1., 0.], [.8, .6], [0., 1.]])
text = np.array([[.8, .6], [1., 0.], [0., 1.]])
sim = image @ text.T


def contrast(s, temperature):
    if not np.isfinite(temperature) or temperature <= 0:
        raise ValueError("temperature must be positive")
    if s.ndim != 2 or not len(s) or s.shape[0] != s.shape[1]:
        raise ValueError("expected a square matrix")
    if not np.isfinite(s).all():
        raise ValueError("expected finite similarity")
    z = s / temperature
    log_den = np.logaddexp.reduce(z, axis=1)
    return (log_den - z.diagonal()).mean()


def loss(t):
    return (contrast(sim, t) + contrast(sim.T, t)) / 2


print(sim, round(loss(.1), 3))
assert list(sim.argmax(axis=1)) == [1, 0, 2]
