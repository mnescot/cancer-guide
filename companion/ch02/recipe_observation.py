# What the learner sees: recorded outcome = true outcome x captured.
m = 200_000
region = rng.integers(0, 2, m)              # 0 = near the center, 1 = far
truth = rng.random(m) < 0.20                # same true risk everywhere
capture = np.where(region == 0, 0.90, 0.50) # chance an event is recorded
recorded = truth & (rng.random(m) < capture)
for r, name in enumerate(["near", "far"]):
    print(f"{name}: true rate {truth[region == r].mean():.3f}, "
          f"recorded rate {recorded[region == r].mean():.3f}")
# A model fitted to the records learns the product, not the risk.
learned = LogisticRegression().fit(region.reshape(-1, 1), recorded)
print("model's risk for near, far:",
      np.round(learned.predict_proba([[0], [1]])[:, 1], 3))
near, far = learned.predict_proba([[0], [1]])[:, 1]
assert abs(near - 0.18) < 0.01 and abs(far - 0.10) < 0.01
