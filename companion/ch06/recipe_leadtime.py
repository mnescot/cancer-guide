# Screening that saves no one can still "improve" five-year survival.
import numpy as np

rng = np.random.default_rng(66)
cases = 50_000
# Years in the detectable, symptom-free (preclinical) phase: slow tumors
# stay there longer. Death comes after the symptomatic date and is NOT
# changed by screening anywhere in this simulation.
sojourn = rng.exponential(3.0, cases)
onset = rng.uniform(0, 1, cases)             # phase starts between screens
symptoms = onset + sojourn                   # diagnosis without screening
death = symptoms + rng.exponential(1.5 + 0.5 * sojourn)

# Annual screens at years 1, 2, 3, ...; each finds a preclinical tumor
# with probability 0.8. The first successful screen fixes the diagnosis.
found = np.full(cases, np.inf)
for year in range(1, 40):
    eligible = (found == np.inf) & (onset < year) & (year < symptoms)
    hit = eligible & (rng.random(cases) < 0.8)
    found[hit] = year
screen_detected = found < np.inf
diagnosis = np.where(screen_detected, found, symptoms)


def five_year(start, keep=slice(None)):
    return float(np.mean((death - start)[keep] > 5))


print(f"screen-detected fraction      {screen_detected.mean():.3f}")
print(f"mean lead time (years)        "
      f"{(symptoms - diagnosis)[screen_detected].mean():.2f}")
print(f"5-year survival, no screening {five_year(symptoms):.3f}")
print(f"5-year survival, screening    {five_year(diagnosis):.3f}")
print(f"mean time of death, both     {death.mean():.2f}")
# Length bias: clock both groups from the SAME origin (symptom date).
print(f"mean sojourn: screen-detected "
      f"{sojourn[screen_detected].mean():.2f}, "
      f"other {sojourn[~screen_detected].mean():.2f}")
print(f"5-year survival from symptoms: screen-detected "
      f"{five_year(symptoms, screen_detected):.3f}, "
      f"other {five_year(symptoms, ~screen_detected):.3f}")
assert five_year(diagnosis) > five_year(symptoms)     # lead time + length
assert sojourn[screen_detected].mean() > sojourn[~screen_detected].mean()
