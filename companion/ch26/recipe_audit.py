# Audit selection, coverage and calibration for missing and present scores.
chosen = np.argsort(-p.reshape(-1, 12), axis=1, kind="stable")[:, :3]
reviewed = np.zeros((60, 12), dtype=bool)
np.put_along_axis(reviewed, chosen, True, axis=1)
assert np.all(reviewed.sum(1) == 3)
for label, mask in [("missing", missing[late]), ("present", ~missing[late])]:
    observed = y[late][mask]
    selected = reviewed.ravel()[mask]
    print(label, "reviewed", selected.sum(), "of", mask.sum(),
          "events covered", observed[selected].sum(), "of", observed.sum(),
          "mean forecast error", round(float((p[mask] - observed).mean()), 3))
assert np.isclose(y[late].mean(), 181/720)
assert np.isclose(compare(3)[3], .4833)
