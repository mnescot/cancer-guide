import numpy as np
from matplotlib.figure import Figure

p = np.array([.1, .3, .5, .7, .9])
n = np.array([100, 80, 50, 25, 10])
k = np.array([12, 20, 25, 15, 7])
f, z = k / n, 1.96
den = 1 + z**2 / n
mid = (f + z**2 / (2*n)) / den
half = z * np.sqrt(f*(1-f)/n + z**2/(4*n*n)) / den
fig = Figure(figsize=(5, 4), layout="constrained")
ax = fig.subplots()
ax.plot([0, 1], [0, 1], "--", color="gray")
ax.errorbar(p, f, yerr=[f-mid+half, mid+half-f], fmt="o")
ax.set(xlabel="Predicted", ylabel="Observed",
       xlim=(0, 1), ylim=(0, 1))
print("interval widths", (2 * half).round(2))
assert half[-1] > half[0]
