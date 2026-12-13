# Neighborhood enrichment depends on what the permutation holds fixed.
import numpy as np
from scipy.spatial import cKDTree

rng = np.random.default_rng(29)

# Closed-form check from the text: 20 cells of type A and 30 of type B.
p_unlike = 2 * (20 / 50) * (30 / 49)
assert round(p_unlike, 3) == 0.490

# A synthetic section, 1000 x 600 micrometers. The left part is a tumor
# nest that holds nearly all T cells and tumor cells; the right is stroma.
n = 900
xy = np.column_stack([rng.uniform(0, 1000, n), rng.uniform(0, 600, n)])
nest = xy[:, 0] < 450
label = np.where(nest,
                 rng.choice(["T", "tumor", "stroma"], n, p=[.30, .60, .10]),
                 rng.choice(["T", "tumor", "stroma"], n, p=[.04, .03, .93]))
edges = cKDTree(xy).query_pairs(r=40.0, output_type="ndarray")  # radius graph


def unlike_edges(labels, a="T", b="tumor"):
    """Number of graph edges that join one cell of type a and one of b."""
    first, second = labels[edges[:, 0]], labels[edges[:, 1]]
    return int(np.sum(((first == a) & (second == b))
                      | ((first == b) & (second == a))))


def shuffled(labels, groups):
    """Permute labels separately within each group of cells."""
    out = labels.copy()
    for g in np.unique(groups):
        members = np.flatnonzero(groups == g)
        out[members] = labels[rng.permutation(members)]
    return out


observed = unlike_edges(label)
draws = 999
nulls = {"whole section": np.zeros(n, dtype=int), "within compartment": nest}
p_values = {}
print(f"{len(edges)} edges; observed T-tumor edges: {observed}")
for name, groups in nulls.items():
    sims = np.array([unlike_edges(shuffled(label, groups))
                     for _ in range(draws)])
    p_values[name] = (1 + np.sum(sims >= observed)) / (draws + 1)
    print(f"{name:18} null mean {sims.mean():6.1f}  sd {sims.std():5.1f}  "
          f"Monte Carlo p = {p_values[name]:.3f}")

# The global shuffle finds 'enrichment' that is only shared location.
assert p_values["whole section"] <= 0.002
assert p_values["within compartment"] > 0.05
