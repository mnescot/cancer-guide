# Unequal response by contact mode: complete-case mean, standardized mean,
# and a sensitivity shift for the people who did not answer.
# Fictional burden scale, 0 (none) to 10 (worst). Counts are per stratum.
enrolled = {"web": 80, "telephone": 20}       # everyone invited
responded = {"web": 72, "telephone": 8}       # questionnaires returned
mean_seen = {"web": 3.0, "telephone": 7.0}    # mean among responders

total = sum(enrolled.values())


def complete_case():
    """Average the questionnaires that came back, ignoring who is missing."""
    points = sum(responded[s] * mean_seen[s] for s in enrolled)
    return points / sum(responded.values())


def standardized(shift=None):
    """Weight each stratum by its share of everyone ENROLLED.

    `shift` maps a stratum to how much worse (in scale points) its
    non-responders are assumed to be than its responders. With no shift,
    non-responders are assumed to resemble responders in the same stratum,
    which is a missing-at-random assumption given contact mode.
    """
    shift = shift or {}
    cohort_points = 0.0
    for s in enrolled:
        missing = enrolled[s] - responded[s]
        assumed_missing_mean = mean_seen[s] + shift.get(s, 0.0)
        cohort_points += responded[s] * mean_seen[s]
        cohort_points += missing * assumed_missing_mean
    return cohort_points / total


print("complete-case mean      ", round(complete_case(), 2))
print("standardized to enrolled", round(standardized(), 2))
print("telephone missing at 9  ", round(standardized({"telephone": 2.0}), 2))
assert round(complete_case(), 2) == 3.40
assert round(standardized(), 2) == 3.80
assert round(standardized({"telephone": 2.0}), 2) == 4.04

# The tipping point: how much worse must the twelve missing telephone
# responders be for the cohort mean to reach the action threshold of 4?
threshold = 4.0
missing_phone = enrolled["telephone"] - responded["telephone"]
tipping_shift = (threshold - standardized()) * total / missing_phone
print("shift that reaches 4.0  ", round(tipping_shift, 2))
assert abs(standardized({"telephone": tipping_shift}) - threshold) < 1e-9
