# Compare naive and sampling-weighted sensitivity.
from fractions import Fraction

flagged_cases, sampled_misses = 50, 5
sampling_fraction = Fraction(950, 9500)
estimated_misses = sampled_misses / sampling_fraction
weighted = flagged_cases / (flagged_cases + estimated_misses)
naive = flagged_cases / (flagged_cases + sampled_misses)
print("verified only", round(naive, 3), "weighted", float(weighted))
assert weighted == Fraction(1, 2)
