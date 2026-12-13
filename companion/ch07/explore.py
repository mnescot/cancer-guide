mask = donor == "A"
more = np.r_[state, state[mask]]
assert more.mean() > pooled
assert np.tile(state[mask], 2).mean() == by_donor["A"]
print(round(more.mean(), 3), round(equal, 3))
