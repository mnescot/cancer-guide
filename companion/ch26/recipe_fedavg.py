# Federated averaging for logistic regression at three synthetic hospitals.
import numpy as np

rng = np.random.default_rng(26)
site_sizes = [600, 300, 100]
case_mix = [0.0, 0.5, -1.0]           # mean of the features at each site
baseline = [-1.0, -1.0, 0.5]          # site-specific intercept (log odds)
slopes = np.array([1.0, -0.8])


def make_site(n, shift, intercept):
    x = rng.normal(shift, 1.0, size=(n, 2))
    risk = 1 / (1 + np.exp(-(x @ slopes + intercept)))
    return np.c_[x, np.ones(n)], rng.binomial(1, risk)


sites = [make_site(*args) for args in zip(site_sizes, case_mix, baseline)]
pooled_x = np.vstack([x for x, _ in sites])       # never built in practice:
pooled_y = np.concatenate([y for _, y in sites])  # here it is the reference


def gradient(w, x, y):
    """Gradient of the mean log loss of a logistic model."""
    return x.T @ (1 / (1 + np.exp(-x @ w)) - y) / len(y)


def log_loss(w, x=pooled_x, y=pooled_y):
    z = x @ w
    return float(np.mean(np.log1p(np.exp(z)) - y * z))


def local_update(w, x, y, steps, rate):
    w = w.copy()
    for _ in range(steps):
        w -= rate * gradient(w, x, y)
    return w


def fed_round(w, steps, rate, present=(0, 1, 2)):
    """One round: local training, then a sample-size-weighted average."""
    returned = [local_update(w, *sites[k], steps, rate) for k in present]
    return np.average(returned, axis=0,
                      weights=[site_sizes[k] for k in present])


def train(steps, rounds=400, rate=0.5, present=(0, 1, 2)):
    w = np.zeros(3)
    for _ in range(rounds):
        w = fed_round(w, steps, rate, present)
    return w


# Implementation test: one local step equals one pooled gradient step.
start = np.zeros(3)
central_step = start - 0.5 * gradient(start, pooled_x, pooled_y)
assert np.allclose(fed_round(start, 1, 0.5), central_step)

best = local_update(start, pooled_x, pooled_y, 5000, 0.5)   # pooled optimum
print(f"pooled optimum      loss {log_loss(best):.4f}  w {best.round(2)}")
for steps in (1, 5, 50):
    w = train(steps)
    print(f"{steps:2} local steps      loss {log_loss(w):.4f}  "
          f"distance {np.linalg.norm(w - best):.3f}")
w_absent = train(5, present=(0, 1))                # smallest site offline
x_small, y_small = sites[2]
print(f"site 3 absent       loss {log_loss(w_absent):.4f}  on site 3 alone "
      f"{log_loss(w_absent, x_small, y_small):.4f} "
      f"vs {log_loss(train(5), x_small, y_small):.4f} when present")
