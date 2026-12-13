# Check the step-up decision using adjusted p-values.
import numpy as np
from scipy.stats import false_discovery_control

p_values = np.array([.008, .019, .041, .40])
ranks = np.arange(1, len(p_values) + 1)
passed = p_values <= .05 * ranks / len(p_values)
last_rank = max(ranks[passed], default=0)
adjusted = false_discovery_control(p_values, method="bh")
print("adjusted", adjusted, "reject through rank", last_rank)
assert last_rank == 2 and np.array_equal(adjusted <= .05, ranks <= last_rank)
