lost = scores.copy()
lost[:, 1] = np.nan
q = combine(lost)
print(q, "newly excluded", sum(np.isfinite(p) & np.isnan(q)))
assert np.isfinite(q).sum() == 2
