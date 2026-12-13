# Logistic regression from first principles, checked against scikit-learn.
import numpy as np
from sklearn.linear_model import LogisticRegression

rng = np.random.default_rng(11)
n = 4000
# Two standardized features for each simulated patient.
age = rng.normal(size=n)                 # age, in standard deviations
marker = rng.normal(size=n)              # a blood marker, standardized
X = np.column_stack([age, marker])
true_w, true_b = np.array([0.8, 1.2]), -1.5
p_true = 1 / (1 + np.exp(-(X @ true_w + true_b)))
y = (rng.random(n) < p_true).astype(float)      # 1 = event, 0 = no event


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


def log_loss(w, b, X, y):
    p = sigmoid(X @ w + b)
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))


def fit(X, y, rate=0.5, steps=2000):
    """Gradient descent on the average log loss."""
    w, b = np.zeros(X.shape[1]), 0.0
    history = []
    for _ in range(steps):
        error = sigmoid(X @ w + b) - y          # p - y for every patient
        w -= rate * X.T @ error / len(y)        # gradient for the weights
        b -= rate * error.mean()                # gradient for the intercept
        history.append(log_loss(w, b, X, y))
    return w, b, history


w, b, history = fit(X, y)
reference = LogisticRegression(C=1e6).fit(X, y)  # C large: no regularization
print("gradient descent:", np.round(w, 3), round(b, 3))
print("scikit-learn:    ", np.round(reference.coef_[0], 3),
      round(float(reference.intercept_[0]), 3))
print("loss: start", round(float(np.log(2)), 4),
      "-> end", round(history[-1], 4))
assert np.allclose(w, reference.coef_[0], atol=1e-3)
assert abs(b - reference.intercept_[0]) < 1e-3
assert history[-1] < history[0] < np.log(2)
