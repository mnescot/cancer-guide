# Discrimination and calibration are different properties of a model.
from sklearn.metrics import brier_score_loss, roc_auc_score

p_hat = sigmoid(X[test] @ w + b)            # the fitted model's probabilities
overconfident = sigmoid(3 * (X[test] @ w + b))   # same ranking, pushed to 0/1
rows = [("fitted model", p_hat), ("overconfident", overconfident),
        ("everyone at prevalence", np.full(2000, y[test].mean()))]
print(f"{'model':24}{'AUC':>7}{'Brier':>8}{'mean p':>8}")
for name, p in rows:
    print(f"{name:24}{roc_auc_score(y[test], p):7.3f}"
          f"{brier_score_loss(y[test], p):8.3f}{p.mean():8.3f}")
# A monotone change of scale cannot change the ranking, so AUC is identical...
assert roc_auc_score(y[test], p_hat) == roc_auc_score(y[test], overconfident)
# ...but it makes the probabilities worse.
assert brier_score_loss(y[test], overconfident) > brier_score_loss(
    y[test], p_hat)

# Calibration table: group by predicted risk, compare with what happened.
edges = np.quantile(p_hat, [0, .2, .4, .6, .8, 1])
group = np.clip(np.digitize(p_hat, edges[1:-1]), 0, 4)
print("fifth  mean predicted  observed rate  (overconfident version)")
for g in range(5):
    m = group == g
    print(f"{g + 1:5}  {p_hat[m].mean():14.3f}  {y[test][m].mean():13.3f}"
          f"  {overconfident[m].mean():10.3f}")

# The irreducible part of squared error: q(1-q) + (p-q)^2 at q = 0.2.
q = 0.20
for p in [0.20, 0.50, 0.0]:
    print(f"forecast {p:.2f}: expected Brier {q*(1-p)**2 + (1-q)*p**2:.2f}"
          f" = {q*(1-q):.2f} + {(p-q)**2:.2f}")
