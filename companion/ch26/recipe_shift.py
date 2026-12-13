# Separate outcome drift and missingness with paired simulations.
# Hold the fitted model and latent population fixed across four scenarios.
sim = np.random.default_rng(847)
n = 12000
prior = sim.poisson(1.3, n)
symptom = sim.normal(size=n)
unseen = sim.random(n)
base_logit = -2.8 + .55 * prior + 1.4 * symptom

for missing_rate in (.10, .35):
    data = np.c_[prior, np.where(unseen < missing_rate, np.nan, symptom)]
    pred = model.predict_proba(data)[:, 1]
    selected = queue(pred)
    for offset in (0., .6):
        true_prob = 1 / (1 + np.exp(-base_logit - offset))
        # Conditional expected squared loss, averaged over all episodes.
        brier = np.mean(true_prob * (1 - true_prob) + (true_prob - pred)**2)
        expected_yield = true_prob.reshape(-1, 12)[selected].mean()
        print("missing, shift, mean prediction, risk, Brier, expected yield")
        print(np.round([missing_rate, offset, pred.mean(), true_prob.mean(),
                        brier, expected_yield], 4))
        assert 0 <= brier <= 1 and 0 <= expected_yield <= 1
