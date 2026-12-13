"""Geometry checks behind contour and dose evaluation (unitless toys)."""
import numpy as np


# 1. Overlap depends on shape. Shift two structures sideways by one cell.
def dice(p, q):
    return 2 * (p & q).sum() / (p.sum() + q.sum())


def shifted_dice(length, width, shift=1):
    grid = np.zeros((length + 4, width + 4), dtype=bool)
    grid[2:2 + length, 1:1 + width] = True
    return dice(grid, np.roll(grid, shift, axis=1))


print("Dice after a one-cell shift: thin", shifted_dice(40, 2),
      "square", shifted_dice(40, 40))
assert (shifted_dice(40, 2), shifted_dice(40, 40)) == (0.50, 0.975)


# 2. A dose-volume summary must weight each sample by the volume it stands
#    for. One cell of 1 unit is above threshold; one cell of 3 units is not.
def fraction_at_least(field, level, volume):
    return np.average(field >= level, weights=volume)


field, volume = np.array([1.0, 0.0]), np.array([1.0, 3.0])
by_count = (field >= 0.5).mean()
by_volume = fraction_at_least(field, 0.5, volume)
resampled = np.array([1.0, 0.0, 0.0, 0.0])          # the large cell, split
print("fraction above threshold:", by_count, by_volume,
      (resampled >= 0.5).mean())
assert (by_count, by_volume, (resampled >= 0.5).mean()) == (0.5, 0.25, 0.25)


# 3. Resampling across frames. A maps source indices to millimetres, B does
#    the same for the target, and T moves source millimetres into the target
#    frame. To fill a target voxel we walk backwards: index -> mm -> mm ->
#    index. All matrices are homogeneous (last row 0 0 1).
def affine(spacing, origin, quarter_turns=0):
    c, s = [(1, 0), (0, 1), (-1, 0), (0, -1)][quarter_turns % 4]
    m = np.array([[c, -s, origin[0]], [s, c, origin[1]], [0, 0, 1.0]])
    return m @ np.diag([spacing[0], spacing[1], 1.0])


A = affine((0.5, 2.0), (-3.0, 7.0))                 # source grid
B = affine((2.0, 0.5), (10.0, -4.0))                # target grid, anisotropic
T = affine((1.0, 1.0), (5.0, 2.0), quarter_turns=1)  # rotate 90, then move
to_source = np.linalg.inv(A) @ np.linalg.inv(T) @ B

landmark_source = np.array([3.0, 1.0, 1.0])         # an off-axis landmark
landmark_mm = T @ A @ landmark_source               # where it is in target mm
landmark_target = np.linalg.inv(B) @ landmark_mm    # its target index
assert np.allclose(to_source @ landmark_target, landmark_source)

wrong = np.linalg.inv(T) @ np.linalg.inv(A) @ B     # two factors swapped
forgot = np.linalg.inv(A) @ T @ B                   # inverse not applied
print("recovered", (to_source @ landmark_target)[:2],
      "swapped", (wrong @ landmark_target)[:2],
      "not inverted", (forgot @ landmark_target)[:2])
assert not np.allclose(wrong @ landmark_target, landmark_source)
assert not np.allclose(forgot @ landmark_target, landmark_source)
