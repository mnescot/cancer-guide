print(loss(.1), loss(.01))
assert loss(.01) > loss(.1)
assert np.array_equal(sim.argmax(1), (sim / .01).argmax(1))
