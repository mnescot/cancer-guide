# Check calibration in the evaluation period, then test an intercept update.
y_late, day_late = y[late], days[late]
edges_cal = np.quantile(p, [0, .25, .5, .75, 1])
group = np.clip(np.searchsorted(edges_cal, p, side="right") - 1, 0, 3)
print("quartile of forecast: n, mean forecast, observed rate")
for g in range(4):
    in_g = group == g
    print(g + 1, in_g.sum(), round(float(p[in_g].mean()), 3),
          round(float(y_late[in_g].mean()), 3))


def intercept_shift(prob, outcome, steps=25):
    """Maximum-likelihood constant to add to the log odds (Newton steps)."""
    z, a = np.log(prob / (1 - prob)), 0.0
    for _ in range(steps):
        q = 1 / (1 + np.exp(-(z + a)))
        a += (outcome - q).sum() / (q * (1 - q)).sum()
    return a


def shifted(prob, a):
    return 1 / (1 + np.exp(-(np.log(prob / (1 - prob)) + a)))


# Estimate the shift on days 120-149 only; judge it on days 150-179.
first_half = day_late < 150
a_hat = intercept_shift(p[first_half], y_late[first_half])
p_new = shifted(p, a_hat)
second = ~first_half
print("estimated shift in log odds", round(a_hat, 3))
for name, prob in (("original", p), ("updated", p_new)):
    print(name, "days 150-179: mean forecast",
          round(float(prob[second].mean()), 3), "observed",
          round(float(y_late[second].mean()), 3), "Brier",
          round(float(np.mean((prob[second] - y_late[second])**2)), 4))
# A constant added to every log odds cannot change any morning's order.
same_queue = np.array_equal(
    np.argsort(-p.reshape(-1, 12), axis=1, kind="stable"),
    np.argsort(-p_new.reshape(-1, 12), axis=1, kind="stable"))
print("queues unchanged by the update:", same_queue)
assert same_queue and a_hat > 0
