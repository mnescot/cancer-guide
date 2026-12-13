# Cells are not replicates: cell-level tests against pseudobulk tests.
import numpy as np
from scipy.stats import false_discovery_control, ttest_ind

rng = np.random.default_rng(16)
n_donors, n_genes, n_true = 12, 200, 10
treated = np.arange(n_donors) >= 6                   # 6 control, 6 treated
cells_per_donor = rng.integers(100, 600, n_donors)

# Each donor has its own expression level for every gene (donor sd 0.3 on
# the log scale). Treatment multiplies five genes by 2.5, divides five
# others by 2.5, and changes nothing else.
base = np.log(rng.gamma(2.0, 1.0, n_genes) + 0.5)
donor_shift = rng.normal(0.0, 0.3, (n_donors, n_genes))
effect = np.zeros(n_genes)
effect[:n_true] = np.log(2.5) * np.repeat([1, -1], n_true // 2)

donor_of_cell = np.repeat(np.arange(n_donors), cells_per_donor)
log_mean = (base + donor_shift[donor_of_cell]
            + np.outer(treated[donor_of_cell], effect))
depth = rng.lognormal(0.0, 0.4, donor_of_cell.size)[:, None]
counts = rng.poisson(np.exp(log_mean) * depth)       # cells x genes


def log_cpm(matrix):
    """Log of counts per 10,000 after dividing each row by its total."""
    return np.log1p(matrix / matrix.sum(axis=1, keepdims=True) * 1e4)


# Analysis A: every cell is treated as an independent observation.
cells = log_cpm(counts)
p_cell = ttest_ind(cells[treated[donor_of_cell]],
                   cells[~treated[donor_of_cell]], equal_var=False).pvalue

# Analysis B: sum raw counts within each donor, then compare 6 with 6.
pseudobulk = np.array([counts[donor_of_cell == d].sum(axis=0)
                       for d in range(n_donors)])
bulk = log_cpm(pseudobulk)
p_bulk = ttest_ind(bulk[treated], bulk[~treated]).pvalue

null = np.arange(n_genes) >= n_true
summary = {}
for name, p in [("cell-level", p_cell), ("pseudobulk", p_bulk)]:
    called = false_discovery_control(p, method="bh") <= 0.05
    summary[name] = (int(called[~null].sum()), int(called[null].sum()))
    print(f"{name:10} null genes with p<0.05: {np.mean(p[null] < 0.05):.2f}"
          f"   after BH: {summary[name][0]} true, {summary[name][1]} false")

print("cells:", donor_of_cell.size, " donors:", n_donors)
assert np.mean(p_cell[null] < 0.05) > 0.5            # mostly false alarms
assert np.mean(p_bulk[null] < 0.05) < 0.10           # close to nominal 5%
assert summary["pseudobulk"][1] <= 1 and summary["pseudobulk"][0] >= 7
