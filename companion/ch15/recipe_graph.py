# Molecules as graphs: a circular fingerprint and one message-passing step.
# Atoms are nodes and bonds are edges; hydrogen atoms are left implicit.
import zlib

import numpy as np

# name: (atom symbols, bonds as (atom index, atom index, bond order))
MOLECULES = {
    "ethanol": ("CCO", [(0, 1, 1), (1, 2, 1)]),
    "propanol": ("CCCO", [(0, 1, 1), (1, 2, 1), (2, 3, 1)]),
    "acetic acid": ("CCOO", [(0, 1, 1), (1, 2, 2), (1, 3, 1)]),
}


def adjacency(atoms, bonds):
    """For each atom, the list of (neighbor index, bond order)."""
    adj = [[] for _ in atoms]
    for i, j, order in bonds:
        adj[i].append((j, order))
        adj[j].append((i, order))
    return adj


def stable_hash(item):
    """A hash that is the same in every Python session."""
    return zlib.crc32(repr(item).encode())


def circular_features(atoms, bonds, radius=2):
    """Identifiers of the neighborhoods of radius 0..radius of every atom."""
    adj = adjacency(atoms, bonds)
    ids = [stable_hash((a, len(adj[i]))) for i, a in enumerate(atoms)]
    features = set(ids)
    for _ in range(radius):
        ids = [stable_hash((ids[i], sorted((o, ids[j]) for j, o in adj[i])))
               for i in range(len(atoms))]
        features |= set(ids)
    return features


def tanimoto(x, y):
    """Shared features divided by features present in either molecule."""
    return len(x & y) / len(x | y)


def tanimoto_counts(a, b, c):
    """The same quantity from bit counts: a and b set, c set in both."""
    return c / (a + b - c)


def readout(atoms, bonds, rounds=2):
    """Sum-aggregation message passing, then a sum over atoms."""
    adj = adjacency(atoms, bonds)
    h = np.array([[a == "C", a == "O"] for a in atoms], dtype=float)
    for _ in range(rounds):
        h = h + np.array([sum(h[j] for j, _ in adj[i]) for i in range(len(h))])
    return h.sum(axis=0)


features = {name: circular_features(*mol) for name, mol in MOLECULES.items()}
for other in ("propanol", "acetic acid"):
    print(f"ethanol vs {other}: "
          f"{tanimoto(features['ethanol'], features[other]):.2f}")
print("hand example:", round(tanimoto_counts(30, 40, 25), 3))

# Renumbering the atoms must change neither fingerprint nor readout.
relabeled = ("OCC", [(1, 2, 1), (0, 1, 1)])           # ethanol, written O-C-C
assert circular_features(*relabeled) == features["ethanol"]
assert np.allclose(readout(*relabeled), readout(*MOLECULES["ethanol"]))
assert round(tanimoto_counts(30, 40, 25), 3) == 0.556
