# Three missing-data mechanisms on one synthetic cohort, three estimators.
# Scale: fictional symptom burden, 0 (none) to 10 (worst).
import numpy as np
from sklearn.linear_model import LinearRegression, LogisticRegression

rng = np.random.default_rng(21)
n = 4000
baseline = np.clip(rng.normal(5.0, 2.0, n), 0, 10)
# Follow-up burden tracks baseline, with person-level noise.
followup = np.clip(1.0 + 0.7 * baseline + rng.normal(0, 1.5, n), 0, 10)
truth = followup.mean()                     # known only in a simulation


def logistic(u):
    return 1 / (1 + np.exp(-u))


# Probability that a person returns the follow-up questionnaire.
response_probability = {
    "MCAR": np.full(n, 0.70),                    # a coin flip
    "MAR": logistic(2.6 - 0.35 * baseline),      # driven by OBSERVED baseline
    "MNAR": logistic(3.0 - 0.45 * followup),     # driven by the UNSEEN answer
}


def complete_case(y, seen):
    return y[seen].mean()


def inverse_probability_weighted(y, seen, x):
    """Model response from baseline; weight responders by 1 / Pr(respond)."""
    model = LogisticRegression().fit(x.reshape(-1, 1), seen)
    p = model.predict_proba(x.reshape(-1, 1))[:, 1]
    weights = 1 / p[seen]
    return np.sum(weights * y[seen]) / np.sum(weights), weights


def multiply_imputed(y, seen, x, copies=20, shift=0.0):
    """Regression imputation with noise, repeated; pooled by Rubin's rules.

    `shift` adds a constant to every imputed value: the delta adjustment
    used for sensitivity analysis when MAR is in doubt.
    (For brevity the regression coefficients are not redrawn each time,
    so the between-imputation variance is slightly understated.)
    """
    fit = LinearRegression().fit(x[seen].reshape(-1, 1), y[seen])
    residual_sd = np.std(y[seen] - fit.predict(x[seen].reshape(-1, 1)), ddof=2)
    predicted = fit.predict(x[~seen].reshape(-1, 1))
    means, variances = [], []
    for _ in range(copies):
        completed = y.copy()
        noise = rng.normal(0, residual_sd, predicted.size)
        completed[~seen] = predicted + noise + shift
        means.append(completed.mean())
        variances.append(completed.var(ddof=1) / n)
    within, between = np.mean(variances), np.var(means, ddof=1)
    total_variance = within + (1 + 1 / copies) * between
    return float(np.mean(means)), float(np.sqrt(total_variance))


print(f"true cohort mean {truth:.2f}")
print("mechanism  responded  complete-case   IPW    MI   max weight")
results = {}
for name, p in response_probability.items():
    seen = rng.random(n) < p
    observed = np.where(seen, followup, np.nan)   # what the analyst holds
    cc = complete_case(observed, seen)
    ipw, weights = inverse_probability_weighted(observed, seen, baseline)
    mi, mi_se = multiply_imputed(observed, seen, baseline)
    results[name] = (cc, ipw, mi)
    print(f"{name:9}  {seen.mean():8.0%}  {cc:13.2f}  {ipw:5.2f}  "
          f"{mi:4.2f}  {weights.max():8.1f}")

# MCAR: every estimator is close. MAR: only the two that use baseline are.
assert all(abs(v - truth) < 0.1 for v in results["MCAR"])
assert truth - results["MAR"][0] > 0.2
assert all(abs(v - truth) < 0.1 for v in results["MAR"][1:])
# MNAR: adjusting for baseline helps but cannot remove the bias.
assert all(truth - v > 0.15 for v in results["MNAR"])

# Sensitivity analysis for the MNAR cohort: how much worse than predicted
# must non-responders be before the estimate reaches the truth?
seen = ~np.isnan(observed)
print("\ndelta added to imputed values -> estimated cohort mean (MNAR)")
for delta in (0.0, 0.5, 1.0, 1.5):
    estimate, se = multiply_imputed(observed, seen, baseline, shift=delta)
    print(f"  {delta:3.1f} -> {estimate:.2f} (se {se:.2f})")
