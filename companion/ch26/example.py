import numpy as np

sizes = np.array([90, 9, 1])
updates = np.array([[.1, .2], [.2, .1], [-.9, -.6]])


def average(weights):
    return np.average(updates, axis=0, weights=weights)


people = average(sizes)
centers = average(np.ones(3))
print(people.round(3), centers.round(3))
assert people[0] > 0 > centers[0]
