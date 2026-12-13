# A limit of record-checking: a wrong method, faithfully reported, passes.
import numpy as np
from scipy import stats

rng = np.random.default_rng(29)


def study(donors=6, cells=200, donor_sd=0.5):
    """Two arms with NO true difference; cells share their donor's shift."""
    arms = []
    for _ in range(2):
        shift = rng.normal(0, donor_sd, donors)          # one per donor
        arms.append(shift[:, None] + rng.normal(0, 1, (donors, cells)))
    return arms


treated, control = study()
# The agent's analysis: every cell treated as an independent observation.
p_cells = stats.ttest_ind(treated.ravel(), control.ravel()).pvalue
record = [{"step": "test", "code": "t-test per cell",
           "out": {"p_value": round(float(p_cells), 6)}}]
report = [{"text": "Treated and control cells differ.",
           "value": round(float(p_cells), 6),
           "source": ("test", "p_value")}]
print("cell-level p-value:", f"{p_cells:.2g}")
print("reviewer findings:", review(record, ["test"], report, {}))

# An independent re-analysis with the donor as the unit (Chapter 9).
p_donors = stats.ttest_ind(treated.mean(axis=1), control.mean(axis=1)).pvalue
print("donor-level p-value:", round(float(p_donors), 3))

# How often does each analysis 'find' an effect when none exists?
hits_cells = hits_donors = 0
for _ in range(400):
    t, c = study()
    hits_cells += stats.ttest_ind(t.ravel(), c.ravel()).pvalue < 0.05
    hits_donors += stats.ttest_ind(t.mean(axis=1), c.mean(axis=1)).pvalue < 0.05
print("false-positive rate, cells as units: ", hits_cells / 400)
print("false-positive rate, donors as units:", hits_donors / 400)
assert review(record, ["test"], report, {}) == []     # nothing flagged
assert hits_cells / 400 > 0.5 and hits_donors / 400 < 0.10
