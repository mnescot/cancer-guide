# Audit a retrieval benchmark: multiple positives, then candidate pools.
import numpy as np


def set_loss(similarities, positives, temperature):
    """Minus log of the total probability on every acceptable candidate."""
    z = np.asarray(similarities, dtype=float) / temperature
    z = z - z.max()                                   # stable softmax
    p = np.exp(z) / np.exp(z).sum()
    return -np.log(p[list(positives)].sum())


single = set_loss([0.8, 0.8, 0.6], [0], 0.1)          # only report 0 counts
either = set_loss([0.8, 0.8, 0.6], [0, 1], 0.1)       # reports 0 and 1 count
print(f"single-target loss {single:.3f}, set loss {either:.3f}")
assert (round(single, 3), round(either, 3)) == (0.759, 0.065)

# Four hospitals contribute 100 image-report pairs each. An embedding has
# 4 coordinates that carry a hospital signature (scanner, stain, report
# template) and 32 that carry case-specific content observed with noise.
rng = np.random.default_rng(41)
site = np.repeat(np.arange(4), 100)
signature = np.eye(4)[site]
content = rng.normal(size=(400, 32))


def encode(site_weight, content_weight):
    noisy = content_weight * content + rng.normal(size=(400, 32))
    x = np.hstack([site_weight * signature, noisy])
    return x / np.linalg.norm(x, axis=1, keepdims=True)


def recall_at_1(image, text, same_site_only):
    """Fraction of images whose own report is the top-ranked candidate."""
    scores = image @ text.T
    if same_site_only:                                # harder negatives
        scores = np.where(site[:, None] == site[None, :], scores, -np.inf)
    return (scores.argmax(axis=1) == np.arange(400)).mean()


models = {"site signature only": (30.0, 0.0),
          "A: signature + content": (30.0, 0.95),
          "B: content only": (0.0, 1.0)}
print(f"{'model':24}{'all 400':>8}{'x chance':>9}{'same site':>10}"
      f"{'x chance':>9}")
results = {}
for name, (site_weight, content_weight) in models.items():
    wide, narrow = [], []
    for _ in range(20):                               # average 20 draws
        image = encode(site_weight, content_weight)
        text = encode(site_weight, content_weight)
        wide.append(recall_at_1(image, text, False))
        narrow.append(recall_at_1(image, text, True))
    results[name] = wide, narrow = np.mean(wide), np.mean(narrow)
    print(f"{name:24}{wide:8.3f}{wide * 400:9.1f}{narrow:10.3f}"
          f"{narrow * 100:9.1f}")

wide, narrow = results["site signature only"]
assert 0.007 < wide < 0.013 and 0.007 < narrow < 0.013   # 4x and 1x chance
a, b = results["A: signature + content"], results["B: content only"]
assert a[0] > b[0] and a[1] < b[1]     # the ranking of A and B reverses
