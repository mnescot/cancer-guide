# A synthetic cancer registry: survival by stage under two scanners.
import numpy as np

rng = np.random.default_rng(7)
n = 20_000
# Each simulated patient has a true disease burden that no one observes.
burden = rng.gamma(shape=2.0, scale=1.0, size=n)
# The chance of being alive five years after diagnosis falls as burden rises.
alive = rng.random(n) < np.exp(-0.45 * burden)


def assign_stage(burden, detectable):
    """Label disease as metastatic only when imaging can see the spread."""
    return np.where(burden > detectable, "metastatic",
                    np.where(burden > 1.5, "regional", "localized"))


def survival_by_stage(stage):
    """Five-year survival (%) and patient count for each stage, plus overall."""
    table = {name: (round(100 * alive[stage == name].mean(), 1),
                    int((stage == name).sum()))
             for name in ("localized", "regional", "metastatic")}
    table["all stages"] = (round(100 * alive.mean(), 1), n)
    return table


old = survival_by_stage(assign_stage(burden, detectable=4.0))
new = survival_by_stage(assign_stage(burden, detectable=3.0))
print(f"{'stage':12}{'old scanner':>16}{'new scanner':>16}")
for name in old:
    print(f"{name:12}{old[name][0]:>9}% n={old[name][1]:<5}"
          f"{new[name][0]:>7}% n={new[name][1]:<5}")
# No patient's outcome changed, yet two stages appear to have improved.
assert new["regional"][0] > old["regional"][0]
assert new["metastatic"][0] > old["metastatic"][0]
assert new["all stages"] == old["all stages"]
