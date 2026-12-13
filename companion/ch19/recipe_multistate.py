"""A three-state model: remission, relapse and death over fixed intervals."""
import numpy as np

states = ["remission", "relapse", "death"]
# Row = state now, column = state one interval later. Death is absorbing.
P = np.array([[0.80, 0.15, 0.05],
              [0.20, 0.65, 0.15],
              [0.00, 0.00, 1.00]])
assert np.allclose(P.sum(axis=1), 1)

# Occupancy after two intervals, starting in remission.
two = np.linalg.matrix_power(P, 2)[0]
print("state after two intervals:", dict(zip(states, two.round(4).tolist())))
assert round(two[0], 2) == 0.67

# In remission at BOTH visits is a different, smaller quantity.
stayed = P[0, 0] ** 2
returned = P[0, 1] * P[1, 0]
print(f"never left {stayed:.2f} + relapsed and returned {returned:.2f}")
assert (round(stayed, 2), round(returned, 2)) == (0.64, 0.03)

# First relapse by two intervals, with death as a competing event.
first_relapse = P[0, 1] + P[0, 0] * P[0, 1]
death_first = P[0, 2] + P[0, 0] * P[0, 2]
print(f"first relapse {first_relapse:.2f}, death first {death_first:.2f}, "
      f"neither {stayed:.2f}")
assert np.isclose(first_relapse + death_first + stayed, 1)

# Check by simulation, then look at what visit-only data would hide.
rng = np.random.default_rng(19)
n = 200_000
state_1 = rng.choice(3, size=n, p=P[0])
state_2 = np.array([rng.choice(3, size=(state_1 == s).sum(), p=P[s])
                    for s in range(3)], dtype=object)
end = np.empty(n, dtype=int)
for s in range(3):
    end[state_1 == s] = state_2[s]
in_remission_at_2 = end == 0
hidden = (state_1[in_remission_at_2] == 1).mean()
print(f"simulated occupancy {in_remission_at_2.mean():.3f}; of those, "
      f"{hidden:.3f} relapsed in between")
assert abs(in_remission_at_2.mean() - 0.67) < 0.005
assert abs(hidden - 0.03 / 0.67) < 0.005
