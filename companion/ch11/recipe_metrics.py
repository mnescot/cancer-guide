# Score two models three ways: pooled Dice, lesions found, surface distance.
import numpy as np
from scipy import ndimage
from scipy.optimize import linear_sum_assignment


def dice(pred, ref):
    """Dice coefficient; two empty masks agree perfectly by convention."""
    total = pred.sum() + ref.sum()
    return 1.0 if total == 0 else float(2 * (pred & ref).sum() / total)


def lesion_report(pred, ref, coverage=0.5):
    """Match predicted to reference components one-to-one.

    A pair is admissible when the predicted component covers at least
    `coverage` of the reference lesion. Returns (sensitivity, false marks).
    """
    ref_lab, n_ref = ndimage.label(ref)
    pred_lab, n_pred = ndimage.label(pred)
    if n_ref == 0 or n_pred == 0:
        return (1.0 if n_ref == 0 else 0.0), n_pred
    covered = np.zeros((n_ref, n_pred))
    for i in range(n_ref):
        inside = pred_lab[ref_lab == i + 1]
        for j in range(n_pred):
            covered[i, j] = np.mean(inside == j + 1)
    ok = covered >= coverage
    # Most matches first; total coverage only breaks ties between them.
    value = ok * (1 + covered / (min(n_ref, n_pred) + 1))
    rows, cols = linear_sum_assignment(value, maximize=True)
    matches = int(ok[rows, cols].sum())
    return matches / n_ref, n_pred - matches


def hausdorff_mm(pred, ref, spacing, percentile=100):
    """Symmetric surface distance in mm (95 gives the robust HD95)."""
    def surface(m):
        return m & ~ndimage.binary_erosion(m)
    sp, sr = surface(pred), surface(ref)
    to_ref = ndimage.distance_transform_edt(~sr, sampling=spacing)[sp]
    to_pred = ndimage.distance_transform_edt(~sp, sampling=spacing)[sr]
    return float(np.percentile(np.concatenate([to_ref, to_pred]),
                               percentile))


reference = np.zeros((60, 60), dtype=bool)
reference[5:35, 5:35] = True                 # large lesion, 900 pixels
reference[45:55, 45:55] = True               # small lesion, 100 pixels
model_a = np.zeros_like(reference)
model_a[5:35, 5:35] = True                   # large lesion only
model_b = np.zeros_like(reference)
model_b[5:33, 5:30] = True                   # 700 pixels of the large one
model_b[45:55, 45:55] = True                 # and the small one exactly
model_c = model_a.copy()
model_c[50:54, 10:14] = True                 # A plus a stray 16-pixel mark

for name, pred in [("A", model_a), ("B", model_b), ("C", model_c)]:
    sens, false_marks = lesion_report(pred, reference)
    print(f"model {name}: Dice {dice(pred, reference):.3f}  "
          f"lesion sensitivity {sens:.2f}  false marks {false_marks}")
assert round(dice(model_a, reference), 3) == 0.947
assert round(dice(model_b, reference), 3) == 0.889
assert lesion_report(model_a, reference) == (0.5, 0)
assert lesion_report(model_b, reference) == (1.0, 0)
assert lesion_report(model_c, reference) == (0.5, 1)

# The cube of example.py again: equal Dice, unequal distance at the surface.
cube = np.zeros((8, 8, 8), dtype=bool)
cube[2:6, 2:6, 2:6] = True
mm = (5.0, 0.7, 0.7)                         # z, y, x spacing
for axis, label in [(0, "through-plane"), (2, "in-plane")]:
    moved = np.roll(cube, 1, axis=axis)
    print(f"{label} shift: Dice {dice(moved, cube):.2f}  "
          f"Hausdorff {hausdorff_mm(moved, cube, mm):.1f} mm")
assert np.isclose(hausdorff_mm(np.roll(cube, 1, 0), cube, mm), 5.0)
assert np.isclose(hausdorff_mm(np.roll(cube, 1, 2), cube, mm), 0.7)
