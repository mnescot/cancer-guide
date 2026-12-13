# Map voxel indices to patient coordinates and test the map independently.
import numpy as np
from scipy import ndimage

# Geometry of Worked example 11.1, as a DICOM header would describe it.
origin = np.array([10.0, 20.0, 30.0])       # center of the first voxel, mm
along_row = np.array([0.0, 1.0, 0.0])       # column index grows toward +y
down_column = np.array([-1.0, 0.0, 0.0])    # row index grows toward -x
normal = np.cross(along_row, down_column)   # slice index grows toward +z
row_mm, col_mm, slice_mm = 0.6, 0.8, 3.0    # PixelSpacing is [0.6, 0.8]

# Columns of A: the physical step for one unit of (column, row, slice).
A = np.column_stack([along_row * col_mm, down_column * row_mm,
                     normal * slice_mm])


def to_patient(index, matrix=A):
    """Voxel center (column, row, slice) -> patient coordinates in mm."""
    return origin + matrix @ np.asarray(index, dtype=float)


def to_index(point, matrix=A):
    """Patient coordinates in mm -> fractional (column, row, slice)."""
    return np.linalg.solve(matrix, np.asarray(point, dtype=float) - origin)


voxel = [5, 10, 2]
print("patient point:", to_patient(voxel))
assert np.allclose(to_patient(voxel), [4, 24, 36])

# A transposed matrix is wrong, yet it passes every round trip.
wrong = A.T
assert np.allclose(to_index(to_patient(voxel, wrong), wrong), voxel)
print("transposed map:", to_patient(voxel, wrong))

# Four independent expectations test origin, direction, spacing, handedness.
expected = {(0, 0, 0): (10, 20, 30), (1, 0, 0): (10, 20.8, 30),
            (0, 1, 0): (9.4, 20, 30), (0, 0, 1): (10, 20, 33)}


def agrees(matrix):
    return all(np.allclose(to_patient(index, matrix), point)
               for index, point in expected.items())


print("correct passes:", agrees(A), " transposed passes:", agrees(wrong))
assert agrees(A) and not agrees(wrong)

# Treating an index as a pixel corner shifts everything by half a pixel.
half_pixel = np.linalg.norm(A @ [0.5, 0.5, 0.0])
print("corner-versus-center shift (mm):", round(float(half_pixel), 3))
assert np.isclose(half_pixel, 0.5)

# Resampling a label map: linear interpolation invents a class.
labels = np.zeros((6, 6))
labels[:, :3], labels[:, 3:] = 1, 3         # organ 1 beside organ 3
linear = ndimage.zoom(labels, 2, order=1)
nearest = ndimage.zoom(labels, 2, order=0)
print("values after linear:", np.unique(linear.round(2))[:4], "...")
print("values after nearest:", np.unique(nearest))
assert set(np.unique(nearest)) == {1, 3} and len(np.unique(linear)) > 2
