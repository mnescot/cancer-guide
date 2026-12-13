# A single-cell workflow in miniature, with NumPy and scikit-learn only.
import numpy as np
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import adjusted_rand_score
from sklearn.neighbors import NearestNeighbors

rng = np.random.default_rng(9)
n_cells, n_genes = 1800, 300
types = np.array(["T cell", "myeloid", "tumor"])
truth = rng.choice(3, size=n_cells, p=[0.3, 0.2, 0.5])
donor = rng.choice(["D1", "D2", "D3", "D4", "D5", "D6"], size=n_cells)

# Expected expression: every gene has a baseline; genes 0-19, 20-39 and
# 40-59 are markers of the three types; genes 290-299 are mitochondrial.
profile = np.tile(rng.gamma(0.8, 0.4, n_genes), (3, 1))
for t in range(3):
    profile[t, 20 * t:20 * (t + 1)] *= 5
size = rng.lognormal(0.0, 0.5, n_cells)              # capture efficiency
damaged = rng.random(n_cells) < 0.06                 # stressed, leaky cells
mean = profile[truth] * size[:, None]
mean[damaged, :290] *= 0.15                          # cytoplasmic RNA lost
mean[damaged, 290:] *= 6                             # mitochondrial RNA kept
counts = rng.poisson(mean)                           # cells x genes, integers

# 1. Quality control on per-cell summaries.
total = counts.sum(axis=1)
detected = (counts > 0).sum(axis=1)
pct_mito = 100 * counts[:, 290:].sum(axis=1) / total
keep = (detected >= 40) & (pct_mito < 20)
print(f"zeros in matrix {np.mean(counts == 0):.2f}; kept {keep.sum()} of "
      f"{n_cells} cells; damaged cells removed {np.mean(~keep[damaged]):.0%}")
raw = counts[keep][:, :290]                          # keep the raw counts
truth, donor = truth[keep], donor[keep]

# 2. Normalize each cell to 10,000 counts, then log-transform.
normalized = raw / raw.sum(axis=1, keepdims=True) * 1e4
logged = np.log1p(normalized)

# 3. Highly variable genes: largest variance relative to the mean.
dispersion = normalized.var(axis=0) / (normalized.mean(axis=0) + 1e-9)
hvg = np.argsort(dispersion)[-80:]
print("marker genes among the 80 selected:", int(np.sum(hvg < 60)))

# 4. Scale, reduce with PCA, and build a nearest-neighbor graph.
scaled = (logged[:, hvg] - logged[:, hvg].mean(0)) / logged[:, hvg].std(0)
pcs = PCA(n_components=10, random_state=0).fit_transform(scaled)
neighbors = NearestNeighbors(n_neighbors=15).fit(pcs)
_, index = neighbors.kneighbors(pcs)
same_type = np.mean(truth[index[:, 1:]] == truth[:, None])
print(f"neighbors sharing the cell's true type: {same_type:.2f}")

# 5. Cluster (k-means here; Leiden on the graph in real workflows).
cluster = KMeans(n_clusters=3, n_init=10, random_state=0).fit_predict(pcs)
print(f"agreement with truth (ARI): {adjusted_rand_score(truth, cluster):.2f}")

# 6. Annotate each cluster by its strongest marker block; check donors.
for c in range(3):
    cells = cluster == c
    block = [logged[cells, 20 * t:20 * (t + 1)].mean() for t in range(3)]
    share = max(np.mean(donor[cells] == d) for d in np.unique(donor))
    print(f"cluster {c}: {cells.sum():4} cells -> {types[np.argmax(block)]:8}"
          f" largest donor share {share:.2f}")
assert adjusted_rand_score(truth, cluster) > 0.9 and same_type > 0.9
