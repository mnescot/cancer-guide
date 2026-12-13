# Fit a Cox model by maximizing the partial likelihood; score concordance.
import numpy as np


def fit_cox(x, time, event, steps=25):
    """Newton-Raphson on the partial log-likelihood (no tied event times)."""
    x = np.asarray(x, float).reshape(len(time), -1)
    time, event = np.asarray(time, float), np.asarray(event, bool)
    beta = np.zeros(x.shape[1])
    for _ in range(steps):
        gradient = np.zeros_like(beta)
        hessian = np.zeros((len(beta), len(beta)))
        for i in np.flatnonzero(event):
            at_risk = time >= time[i]                   # the risk set
            w = np.exp(x[at_risk] @ beta)
            w /= w.sum()                    # chance each one is the event
            mean = w @ x[at_risk]
            gradient += x[i] - mean         # observed minus expected
            hessian += (x[at_risk] - mean).T * w @ (x[at_risk] - mean)
        beta = beta + np.linalg.solve(hessian, gradient)
    return beta, np.sqrt(np.diag(np.linalg.inv(hessian)))


def concordance(score, time, event):
    """Harrell's C: among usable pairs, how often the higher score
    belongs to the person whose event came first (ties count one half)."""
    wins = pairs = 0.0
    for i in np.flatnonzero(event):
        later = time > time[i]              # i's event is known to be first
        pairs += later.sum()
        wins += (score[i] > score[later]).sum()
        wins += 0.5 * (score[i] == score[later]).sum()
    return wins / pairs


# Four patients from the chapter: marker x, month, event (1) or censored (0).
x4, t4, e4 = [1, 0, 1, 0], np.array([2., 4, 6, 8]), np.array([1, 1, 1, 0])
beta4, _ = fit_cox(x4, t4, e4)
print("four patients: hazard ratio", round(float(np.exp(beta4[0])), 3),
      " C =", round(concordance(np.array(x4), t4, e4), 3))
assert np.isclose(np.exp(beta4[0]), (1 + np.sqrt(17)) / 2)

# A simulated trial: treatment halves the hazard, the marker raises it.
rng = np.random.default_rng(70)
n = 400
treated = rng.integers(0, 2, n)
marker = rng.normal(size=n)
truth = np.array([np.log(0.5), 0.6])
rate = 0.08 * np.exp(np.column_stack([treated, marker]) @ truth)
event_time = rng.exponential(1 / rate)              # months to relapse
censor_time = rng.uniform(6, 36, n)                 # staggered entry
time = np.minimum(event_time, censor_time)
event = event_time <= censor_time
beta, se = fit_cox(np.column_stack([treated, marker]), time, event)
print(f"events {event.sum()} of {n}")
for name, b, s in zip(["treated", "marker"], beta, se):
    print(f"{name:8} HR {np.exp(b):.2f}  95% CI {np.exp(b - 1.96 * s):.2f}"
          f" to {np.exp(b + 1.96 * s):.2f}")
risk_score = np.column_stack([treated, marker]) @ beta
print("concordance", round(concordance(risk_score, time, event), 3))
assert np.all(np.abs(beta - truth) < 2.5 * se)
