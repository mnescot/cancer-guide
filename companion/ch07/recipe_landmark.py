# Immortal-time bias: "responders live longer" when response does nothing.
import numpy as np

rng = np.random.default_rng(77)
n = 20_000
death = rng.exponential(12.0, n)          # months; unrelated to response
response = rng.exponential(6.0, n)        # month at which a response would
responder = response < death              # be seen, if the patient is alive


def median(values):
    return round(float(np.median(values)), 1)


# Naive: classify by a FUTURE event, start everyone's clock at month 0.
print("from month 0:  responders", median(death[responder]),
      " non-responders", median(death[~responder]))

# Landmark at month 3: keep those alive at 3, classify by what is known
# at month 3, and measure survival from the landmark.
alive = death > 3
early = response <= 3
print("from landmark: responders", median(death[alive & early] - 3),
      " others", median(death[alive & ~early] - 3))
gap = np.median(death[alive & early]) - np.median(death[alive & ~early])
assert np.median(death[responder]) > 2 * np.median(death[~responder])
assert abs(gap) < 0.5
