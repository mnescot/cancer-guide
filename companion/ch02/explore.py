# Overfitting: add uninformative features and watch training and test loss part.
from sklearn.metrics import log_loss as sk_log_loss

train, test = slice(0, 200), slice(2000, 4000)   # a small training set
print("noise features   train loss   test loss")
gaps = []
for extra in [0, 10, 40, 120]:
    noise = rng.normal(size=(n, extra))
    Xn = np.column_stack([X, noise])
    model = LogisticRegression(C=1e6, max_iter=5000).fit(Xn[train], y[train])
    tr = sk_log_loss(y[train], model.predict_proba(Xn[train])[:, 1])
    te = sk_log_loss(y[test], model.predict_proba(Xn[test])[:, 1])
    gaps.append(te - tr)
    print(f"{extra:14}   {tr:10.3f}   {te:9.3f}")
# More parameters always fit the training data better and, here, the test worse.
assert gaps[-1] > gaps[0] and gaps == sorted(gaps)

# Regularization: penalize large weights and recover most of the loss.
Xn = np.column_stack([X, rng.normal(size=(n, 120))])
for C in [1e6, 1.0, 0.05]:
    model = LogisticRegression(C=C, max_iter=5000).fit(Xn[train], y[train])
    te = sk_log_loss(y[test], model.predict_proba(Xn[test])[:, 1])
    print(f"C = {C:<9g} test loss {te:.3f}")
