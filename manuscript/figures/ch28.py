"""Figures for Chapter 28, Capstone: The Morning Review Queue.

The data figures run the companion code so that they always show the numbers
that tools/check_results.py verifies.
"""
import contextlib
import io
import runpy
from pathlib import Path

import numpy as np
from style import (COPPER, FAINT, GREY, INK, NAVY, PALE, SAND, TEAL, Diagram,
                   new_figure, save)

LAB = Path(__file__).resolve().parents[2] / "companion" / "ch28"


def run_lab():
    scope = {}
    with contextlib.redirect_stdout(io.StringIO()):
        for name in ("example.py", "explore.py", "recipe_policy.py", "recipe_shift.py"):
            scope = runpy.run_path(str(LAB / name), init_globals=scope)
    return scope


def project_map():
    """Figure 28.1: the capstone as a sequence of questions, with their home chapters."""
    d = Diagram(10, 4.6)
    rows = [
        [("Decision\nspecification", "Ch. 3"), ("Point-in-time\ndata", "Ch. 4"), ("Temporal\nvalidation design", "Ch. 5"),
         ("Model and\nbaseline", "Ch. 2, 5")],
        [("Queue at fixed\ncapacity", "Ch. 3"), ("Calibration", "Ch. 6"), ("Paired\nuncertainty", "Ch. 5"),
         ("Sensitivity\nanalyses", "Ch. 21, 27")],
        [("Monitoring\nplan", "Ch. 27"), ("Decision\nmemo", "Ch. 3, 20"), ("Prospective\nstudy", "Ch. 20"), None],
    ]
    fills = [PALE, SAND, "white"]
    edges = [TEAL, COPPER, NAVY]
    previous = None
    for r, row in enumerate(rows):
        y = 3.85 - r * 1.45
        for c, item in enumerate(row):
            if item is None:
                continue
            x = 1.3 + c * 2.47
            box = d.box(x, y, item[0], w=1.95, h=0.78, fill=fills[r], edge=edges[r], bold=True, size=7.6)
            d.note(x, y - 0.6, item[1], size=7, color=GREY)
            if previous is not None and previous[1] == y:
                d.arrow(previous, box)
            previous = box
    d.note(8.71, 0.95, "design (top row)\nanalysis (middle)\ndecision (bottom)", size=7.2, italic=True)
    d.save("ch28-project-map")


def timeline():
    """Figure 28.2: development, gap and evaluation periods."""
    fig, ax = new_figure(2.05, grid=False)
    ax.set(xlim=(-6, 196), ylim=(-1.5, 1.9))
    ax.axis("off")
    ax.annotate("", (194, 0), (-4, 0), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.2))
    for x0, x1, color in ((0, 111, TEAL), (111, 120, FAINT), (120, 180, COPPER)):
        ax.axvspan(x0, x1, ymin=0.40, ymax=0.50, color=color)
    for x in (0, 111, 120, 180):
        ax.plot([x, x], [-0.2, 0.2], color=NAVY, lw=1.1)
    for x, label, ha in ((0, "day 0", "center"), (110, "110", "right"), (121, "120", "left"),
                         (180, "180", "center")):
        ax.text(x, -0.36, label, ha=ha, va="top", fontsize=7.2, color=GREY)
    ax.text(55, 0.4, "development: 111 mornings, 1,332 episodes\nfit imputer, scaler and model here",
            ha="center", va="bottom", fontsize=7.5, color=TEAL)
    ax.text(152, 0.4, "forward evaluation: 60 mornings,\n720 episodes, three reviews a day", ha="center",
            va="bottom", fontsize=7.5, color=COPPER)
    ax.annotate("gap: 9 mornings, 108 episodes,\nlabels maturing", (115.5, -0.2), (88, -1.1), ha="center",
                fontsize=7.2, color=GREY, arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
    ax.text(156, -1.1, "baseline log odds +0.6\nmissing symptom 35% (was 10%)", ha="center", va="center",
            fontsize=7.2, color=GREY, style="italic")
    save(fig, "ch28-timeline")


def capacity(scope):
    """Figure 28.3: capture and yield as capacity grows."""
    evaluate, p, use, late = scope["evaluate"], scope["p"], scope["use"], scope["late"]
    slots = np.arange(1, 13)
    cand = [evaluate(p, k) for k in slots]
    base = [evaluate(use[late], k) for k in slots]
    fig, (left, right) = new_figure(2.75, ncols=2)
    for ax, index, title, ylabel in ((left, 1, "Capture", "Fraction of recorded events on the list"),
                                     (right, 2, "Yield", "Fraction of reviews with an event")):
        ax.plot(slots, [c[index] for c in cand], "-o", color=TEAL, ms=3.5, label="candidate model")
        ax.plot(slots, [b[index] for b in base], "--s", color=COPPER, ms=3.5, label="baseline rule")
        ax.axvline(3, color=GREY, lw=0.8, ls=":")
        ax.set(xlabel="Reviews per morning", ylabel=ylabel, title=title, xticks=[1, 3, 6, 9, 12], ylim=(0, 1.02))
    left.legend(loc="lower right")
    left.text(3.25, 0.06, "service\ncapacity", fontsize=7.2, color=GREY)
    right.axhline(181 / 720, color=INK, lw=0.8, ls="-.")
    right.text(11.9, 181 / 720 - 0.075, "prevalence 0.251", ha="right", fontsize=7.2, color=GREY)
    save(fig, "ch28-capacity")


def partition(scope):
    """Figure 28.4: the four agreement groups."""
    tab = scope["tab"]
    names = ["both", "candidate only", "baseline only", "neither"]
    labels = ["Both lists", "Candidate only", "Baseline only", "Neither list"]
    totals = [tab[k][0] for k in names]
    events = [tab[k][1] for k in names]
    fig, ax = new_figure(2.3, grid=False)
    pos = np.arange(4)
    ax.barh(pos, totals, color=FAINT, edgecolor=NAVY, linewidth=0.6, label="episodes")
    ax.barh(pos, events, color=[TEAL, COPPER, COPPER, GREY], edgecolor=NAVY, linewidth=0.6)
    for j, (e, t) in enumerate(zip(events, totals)):
        ax.text(t + 6, j, f"{e} events / {t} episodes", va="center", fontsize=8)
    ax.set(yticks=pos, yticklabels=labels, xlabel="Episodes (darker segment: recorded events)", xlim=(0, 620))
    ax.invert_yaxis()
    save(fig, "ch28-partition")


def uncertainty(scope):
    """Figure 28.5: sampling uncertainty and tie-order sensitivity are different things."""
    evaluate, p, use, late = scope["evaluate"], scope["p"], scope["use"], scope["late"]
    delta = evaluate(p, 3)[0] - evaluate(use[late], 3)[0]
    boot = np.random.default_rng(9).choice(delta, size=(5000, len(delta))).mean(axis=1)
    fig, (left, right) = new_figure(2.7, ncols=2)
    left.hist(boot, bins=np.arange(boot.min() - 1 / 120, boot.max() + 1 / 20, 1 / 30), color=FAINT, edgecolor=NAVY, linewidth=0.5)
    lo, hi = np.quantile(boot, [.025, .975])
    for v in (lo, hi):
        left.axvline(v, color=COPPER, ls="--", lw=1.2)
    left.axvline(delta.mean(), color=TEAL, lw=1.6)
    left.set(xlabel="Extra events covered per morning", ylabel="Bootstrap replicates",
             title="Resampling mornings")
    left.set_ylim(top=left.get_ylim()[1] * 1.35)
    left.text(0.03, 0.97, f"estimate {delta.mean():.3f}\n95% interval\n{lo:.3f} to {hi:.3f}",
              fontsize=7.2, color=INK, va="top", transform=left.transAxes,
              bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
    diff = np.array(scope["diff"])
    values, counts = np.unique(diff, return_counts=True)
    right.bar(values, counts, 0.8, color=FAINT, edgecolor=NAVY, linewidth=0.5)
    right.axvline(29, color=TEAL, lw=1.6)
    for v in np.quantile(diff, [.05, .95]):
        right.axvline(v, color=COPPER, ls="--", lw=1.2)
    right.set(xlabel="Total extra events over 60 mornings", ylabel="Random tie orders",
              title="Reshuffling ties")
    right.set_ylim(top=right.get_ylim()[1] * 1.35)
    right.text(0.97, 0.97, "arrival order: 29\n5th to 95th\npercentile: 22 to 31", fontsize=7.2,
               color=INK, va="top", ha="right", transform=right.transAxes,
               bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
    save(fig, "ch28-uncertainty")


def shift():
    """Figure 28.6: the four scenarios of the controlled shift experiment."""
    labels = ["10%\n0", "10%\n+0.6", "35%\n0", "35%\n+0.6"]
    xlabel = "Missing (top), log-odds shift (bottom)"
    prediction = [0.1673, 0.1673, 0.1758, 0.1758]
    risk = [0.1825, 0.2575, 0.1825, 0.2575]
    expected_yield = [0.4268, 0.5498, 0.3853, 0.4997]
    x = np.arange(4)
    fig, (left, right) = new_figure(2.8, ncols=2)
    left.bar(x - 0.19, prediction, 0.36, color=FAINT, edgecolor=NAVY, linewidth=0.7, label="mean prediction")
    left.bar(x + 0.19, risk, 0.36, color=NAVY, label="mean true risk")
    left.set(xticks=x, ylim=(0, 0.34), title="Average calibration", ylabel="Probability")
    left.set_xticklabels(labels)
    left.set_xlabel(xlabel)
    left.legend(loc="upper left")
    right.bar(x, expected_yield, 0.55, color=[TEAL, TEAL, COPPER, COPPER], edgecolor=NAVY, linewidth=0.7)
    for i, v in enumerate(expected_yield):
        right.text(i, v + 0.012, f"{v:.3f}", ha="center", fontsize=7.5)
    right.set(xticks=x, ylim=(0, 0.66), title="Expected yield of 3 reviews", ylabel="Mean true risk of selected")
    right.set_xticklabels(labels)
    right.set_xlabel(xlabel)
    save(fig, "ch28-shift")


if __name__ == "__main__":
    lab = run_lab()
    assert np.isclose(lab["expected_yield"], 0.4997, atol=5e-5)
    project_map()
    timeline()
    capacity(lab)
    partition(lab)
    uncertainty(lab)
    shift()
