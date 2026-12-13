"""Displays for reviewing a risk model: Wilson intervals, an aligned
calibration panel, ROC and decision curves, and a text alternative.

Every function takes plain arrays and returns a matplotlib Figure, so the
same code can draw a notebook cell, a report page or a figure in the book.
"""
import matplotlib.pyplot as plt
import numpy as np

# Okabe-Ito colors: distinguishable with the common color-vision
# deficiencies. Color is never the only cue: markers and dashes differ too.
BLUE, VERMILLION, GREY, INK = "#0072B2", "#D55E00", "#707070", "#1B1B1B"
PALE = "#DCE9F2"


def wilson(k, n, z=1.96):
    """Wilson score interval for k events among n independent people."""
    k, n = np.asarray(k, float), np.asarray(n, float)
    f = k / n
    center = (f + z**2 / (2 * n)) / (1 + z**2 / n)
    half = z * np.sqrt(f * (1 - f) / n + z**2 / (4 * n**2)) / (1 + z**2 / n)
    return center - half, center + half


def wald(k, n, z=1.96):
    """The textbook 'normal' interval, kept only to show how it fails."""
    f = np.asarray(k, float) / n
    half = z * np.sqrt(f * (1 - f) / n)
    return f - half, f + half


def simulate(n=3000, seed=22):
    """Synthetic predictions from a model that overstates high risks."""
    rng = np.random.default_rng(seed)
    predicted = rng.beta(1.2, 4.5, n)              # most people are low risk
    true_risk = 0.06 + 0.72 * predicted            # the miscalibration
    outcome = (rng.random(n) < true_risk).astype(int)
    return predicted, outcome


def calibration_table(predicted, outcome, edges):
    """One row per non-empty bin. Bins are fixed before looking at outcomes."""
    rows = []
    which = np.digitize(predicted, edges[1:-1])    # bin index for each person
    for b in range(len(edges) - 1):
        inside = which == b
        n = int(inside.sum())
        if n == 0:
            continue                               # an empty bin has no point
        k = int(outcome[inside].sum())
        low, high = wilson(k, n)
        rows.append(dict(
            n=n, events=k, observed=k / n, low=float(low), high=float(high),
            midpoint=float(edges[b] + edges[b + 1]) / 2,     # nominal position
            mean_predicted=float(predicted[inside].mean())))  # honest position
    return rows


def calibration_panel(predicted, outcome, edges, threshold, figsize=(5.75, 6)):
    """Three panels on ONE probability axis: accuracy, evidence, workload."""
    rows = calibration_table(predicted, outcome, edges)
    x = np.array([r["mean_predicted"] for r in rows])
    f = np.array([r["observed"] for r in rows])
    low = np.array([r["low"] for r in rows])
    high = np.array([r["high"] for r in rows])
    fig, (top, middle, bottom) = plt.subplots(
        3, 1, figsize=figsize, sharex=True, layout="constrained",
        gridspec_kw=dict(height_ratios=[3.2, 1, 1.3]))

    # Panel 1: observed frequency against the MEAN forecast in each bin.
    top.plot([0, 1], [0, 1], "--", color=GREY, linewidth=1)
    top.text(0.86, 0.88, "perfect calibration", rotation=45, color=GREY,
             fontsize=7.5, ha="center", va="bottom", rotation_mode="anchor",
             transform_rotates_text=True)
    top.errorbar(x, f, yerr=[f - low, high - f], fmt="o", color=BLUE,
                 ecolor=BLUE, elinewidth=1.2, capsize=3, markersize=5)
    for r in rows:                                 # print n; do not encode it
        top.annotate(f"n={r['n']}", (r["mean_predicted"], r["high"]),
                     textcoords="offset points", xytext=(0, 6),
                     ha="center", fontsize=7, color=INK)
    top.set(ylabel="Observed proportion", ylim=(0, 1.05),
            title="Observed frequency, with 95% Wilson intervals")

    # Panel 2: where the predictions are. Sparse regions deserve less trust.
    middle.hist(predicted, bins=np.linspace(0, 1, 41), color=PALE,
                edgecolor=BLUE, linewidth=0.5)
    middle.set(ylabel="People", title="Distribution of predictions")

    # Panel 3: workload. How many people lie above each candidate threshold?
    grid = np.linspace(0, 1, 201)
    above = [(predicted >= t).sum() for t in grid]
    bottom.plot(grid, above, color=INK, linewidth=1.5)
    flagged = int((predicted >= threshold).sum())
    label_at = (threshold + 0.08, flagged + 0.3 * len(predicted))
    bottom.annotate(f"{flagged} people at or above {threshold:.2f}",
                    (threshold, flagged), xytext=label_at, fontsize=7.5,
                    arrowprops=dict(arrowstyle="-", color=INK))
    bottom.set(xlabel="Predicted risk", ylabel="People at or\nabove threshold",
               xlim=(0, 1), title="Review workload at each threshold")
    for ax in (top, middle, bottom):               # the threshold, everywhere
        ax.axvline(threshold, color=VERMILLION, linestyle=":", linewidth=1.5)
        ax.spines[["top", "right"]].set_visible(False)
    return fig


def roc_points(predicted, outcome):
    """Sensitivity and 1 - specificity at every distinct threshold."""
    order = np.argsort(-predicted)
    hits = np.cumsum(outcome[order])               # true positives so far
    false_alarms = np.cumsum(1 - outcome[order])
    sens = np.concatenate([[0], hits / outcome.sum()])
    fpr = np.concatenate([[0], false_alarms / (1 - outcome).sum()])
    return fpr, sens


def net_benefit(predicted, outcome, t):
    """Net benefit of 'review everyone at or above t' (Chapter 6)."""
    flagged = predicted >= t
    true_pos = np.sum(flagged & (outcome == 1)) / len(outcome)
    false_pos = np.sum(flagged & (outcome == 0)) / len(outcome)
    return true_pos - false_pos * t / (1 - t)


def roc_and_decision(predicted, outcome, threshold, figsize=(5.75, 2.8)):
    """ROC curve with the operating point marked, beside a decision curve."""
    fpr, sens = roc_points(predicted, outcome)
    auc = float(np.sum(np.diff(fpr) * (sens[1:] + sens[:-1]) / 2))
    fig, (left, right) = plt.subplots(1, 2, figsize=figsize,
                                      layout="constrained")
    left.plot(fpr, sens, color=BLUE)
    left.plot([0, 1], [0, 1], "--", color=GREY, linewidth=1)
    at = predicted >= threshold                    # the point we would use
    point = (np.mean(at[outcome == 0]), np.mean(at[outcome == 1]))
    left.plot(*point, "o", color=VERMILLION, markersize=6)
    left.annotate(f"threshold {threshold:.2f}", point, xytext=(8, -12),
                  textcoords="offset points", fontsize=7.5)
    left.set(xlabel="1 - specificity", ylabel="Sensitivity", aspect="equal",
             xlim=(0, 1), ylim=(0, 1), title=f"ROC curve (AUC {auc:.2f})")

    ts = np.linspace(0.01, 0.6, 60)
    prevalence = outcome.mean()
    right.plot(ts, [net_benefit(predicted, outcome, t) for t in ts],
               color=BLUE, label="model")
    right.plot(ts, prevalence - (1 - prevalence) * ts / (1 - ts), "--",
               color=VERMILLION, label="review everyone")
    right.axhline(0, color=GREY, linestyle=":", label="review no one")
    right.set(xlabel="Threshold probability", ylabel="Net benefit",
              ylim=(-0.05, prevalence + 0.03), title="Decision curve")
    right.legend(frameon=False, fontsize=7.5)
    for ax in (left, right):
        ax.spines[["top", "right"]].set_visible(False)
    return fig, auc


def text_alternative(row):
    """A sentence that carries the comparison without the picture."""
    gap = row["observed"] - row["mean_predicted"]
    direction = ("more events than predicted" if gap > 0.02 else
                 "fewer events than predicted" if gap < -0.02 else
                 "about as many events as predicted")
    return (f"{row['events']} of {row['n']} people had the event "
            f"({row['observed']:.0%}; 95% interval {row['low']:.0%} to "
            f"{row['high']:.0%}) where the model predicted "
            f"{row['mean_predicted']:.0%} on average: {direction}.")


def expected_calibration_error(groups):
    """Weighted mean of |observed - predicted| over (pred, events, n)."""
    total = sum(n for _, _, n in groups)
    return sum(n / total * abs(k / n - p) for p, k, n in groups)


if __name__ == "__main__":
    # 1. The chapter's hand calculation: seven events among ten people.
    low, high = wilson(7, 10)
    print(f"Wilson 7/10:  {low:.3f} to {high:.3f}")
    print("Wald   7/10:  {:.3f} to {:.3f}".format(*wald(7, 10)))
    print("Wald  10/10:  {:.3f} to {:.3f}".format(*wald(10, 10)))
    print("Wilson 10/10: {:.3f} to {:.3f}".format(*wilson(10, 10)))
    assert (round(float(low), 3), round(float(high), 3)) == (0.397, 0.892)

    # 2. The aligned panel on 3,000 synthetic predictions.
    predicted, outcome = simulate()
    edges = np.linspace(0, 1, 11)
    rows = calibration_table(predicted, outcome, edges)
    panel = calibration_panel(predicted, outcome, edges, threshold=0.30)
    top = rows[-1]
    print(f"\ntop bin: n={top['n']}, midpoint {top['midpoint']:.2f}, "
          f"mean forecast {top['mean_predicted']:.2f}")
    print("alt text:", text_alternative(top))
    assert top["mean_predicted"] < top["midpoint"]   # forecasts hug the edge

    # 3. Discrimination and clinical usefulness, side by side.
    curves, auc = roc_and_decision(predicted, outcome, threshold=0.30)
    print(f"\nAUC {auc:.2f}; net benefit at 0.30: "
          f"{net_benefit(predicted, outcome, 0.30):.3f}")

    # 4. A pooled point on the diagonal can hide two opposite errors.
    pooled = [(0.20, 20, 100)]
    by_route = {"local": [(0.20, 15, 50)], "outside": [(0.20, 5, 50)]}
    print("\npooled ECE", expected_calibration_error(pooled))
    for route, groups in by_route.items():
        lo, hi = wilson(groups[0][1], groups[0][2])
        print(f"{route:8} ECE {expected_calibration_error(groups):.2f}, "
              f"observed {groups[0][1] / groups[0][2]:.2f} "
              f"({lo:.2f} to {hi:.2f})")
    assert expected_calibration_error(pooled) == 0
