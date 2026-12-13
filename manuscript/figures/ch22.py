"""Figures for Chapter 22, Visualization for Clinical Review.

Figures 22.3 to 22.5 are drawn by the functions of the companion lab
(companion/ch22/recipe_*.py), recolored with the house palette, so the book
and the notebook cannot drift apart.
"""
import runpy
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Wedge
from style import (COPPER, FAINT, GREY, INK, NAVY, PALE, SAND, TEAL, WIDTH, Diagram,
                   new_figure, save)

COMPANION = Path(__file__).resolve().parents[2] / "companion" / "ch22"
review = runpy.run_path(str(COMPANION / "recipe_model_review.py"), run_name="figures")
displays = runpy.run_path(str(COMPANION / "recipe_patient_displays.py"), run_name="figures")
# Functions look colors up in the globals of the file that defined them.
review["wilson"].__globals__.update(BLUE=TEAL, VERMILLION=COPPER, GREY=GREY, INK=INK, PALE=PALE)
displays["kaplan_meier"].__globals__.update(BLUE=TEAL, VERMILLION=COPPER, GREEN="#2E8B57", GREY=GREY, INK=INK,
                                            TILE="#E3E8EA")


def channels():
    """Figure 22.1: the same five numbers through five visual channels."""
    values = np.array([28, 34, 31, 25, 37])
    labels = list("ABCDE")
    fig, axes = new_figure(2.25, ncols=5, grid=False)
    titles = ["Position", "Length", "Angle", "Area", "Color"]
    for ax, title in zip(axes, titles):
        ax.set_title(title, fontsize=8.5, loc="center")
        ax.set(xticks=[], yticks=[])
        for side in ("left", "bottom"):
            ax.spines[side].set_visible(False)
    a = axes[0]
    a.plot(values, np.arange(5)[::-1], "o", color=NAVY, markersize=5)
    a.set(xlim=(20, 40), ylim=(-0.7, 4.7), yticks=np.arange(5)[::-1], xticks=[20, 30, 40])
    a.set_yticklabels(labels, fontsize=7.5)
    a.tick_params(length=0, labelsize=7)
    a.grid(axis="x", color=FAINT, linewidth=0.8)
    a = axes[1]
    a.barh(np.arange(5)[::-1], values, color=NAVY, height=0.6)
    a.set(xlim=(0, 40), ylim=(-0.7, 4.7), yticks=np.arange(5)[::-1], xticks=[0, 20, 40])
    a.set_yticklabels(labels, fontsize=7.5)
    a.tick_params(length=0, labelsize=7)
    a = axes[2]
    start, shades = 90.0, [NAVY, "#3F5C75", "#6F8799", "#A0B1BE", "#D0D9DF"]
    for v, shade, label in zip(values, shades, labels):
        sweep = 360 * v / values.sum()
        a.add_patch(Wedge((0, 0), 1, start - sweep, start, facecolor=shade, edgecolor="white", linewidth=0.8))
        mid = np.deg2rad(start - sweep / 2)
        a.text(0.62 * np.cos(mid), 0.62 * np.sin(mid), label, ha="center", va="center", fontsize=7.5,
               color="white" if shade in shades[:3] else INK)
        start -= sweep
    a.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1))
    a.set_aspect("equal", adjustable="datalim")
    a = axes[3]
    for i, (v, label) in enumerate(zip(values, labels)):
        x, y = [(0.6, 2.3), (2.1, 2.3), (0.6, 0.75), (2.1, 0.75), (1.35, 1.52)][i]
        a.add_patch(Circle((x, y), 0.088 * np.sqrt(v), facecolor=NAVY, edgecolor="none", alpha=0.85))
        a.text(x, y, label, ha="center", va="center", fontsize=7.5, color="white")
    a.set(xlim=(-0.2, 2.9), ylim=(-0.1, 3.2))
    a.set_aspect("equal", adjustable="datalim")
    a = axes[4]
    for i, (v, label) in enumerate(zip(values, labels)):
        shade = plt.cm.Blues(0.25 + 0.7 * (v - 25) / 12)
        a.add_patch(plt.Rectangle((0.1, 4 - i - 0.38), 0.8, 0.76, facecolor=shade, edgecolor="none"))
        a.text(0.5, 4 - i, label, ha="center", va="center", fontsize=7.5, color="white" if v > 30 else INK)
    a.set(xlim=(0, 1), ylim=(-0.7, 4.7))
    fig.supxlabel("easier to compare accurately  " + "←" + " " * 40 + "→" + "  harder to compare accurately",
                  fontsize=7.5, color=GREY)
    save(fig, "ch22-channels")


def wilson_figure():
    """Figure 22.2: where the Wilson interval comes from, and the five-group plot."""
    wilson = review["wilson"]
    n, f, z = 10, 0.7, 1.96
    fig, (left, right) = new_figure(2.95, ncols=2)
    p = np.linspace(0, 1, 400)
    left.plot(p, n * (f - p) ** 2, color=TEAL, label=r"$n(f-p)^2$")
    left.plot(p, z ** 2 * p * (1 - p), "--", color=COPPER, label=r"$z^2 p(1-p)$")
    low, high = (float(v) for v in wilson(7, 10))
    left.fill_between(p, 0, z ** 2 * p * (1 - p), where=(p >= low) & (p <= high), color=SAND)
    for edge in (low, high):
        left.plot([edge, edge], [0, z ** 2 * edge * (1 - edge)], color=NAVY, linewidth=1)
        left.text(edge, -0.07, f"{edge:.3f}", ha="center", va="top", fontsize=7.5, color=NAVY)
    left.plot([f], [0], "o", color=NAVY, markersize=4, clip_on=False)
    left.text(f, 0.09, "f = 0.7", ha="center", fontsize=7.5, color=NAVY)
    left.text((low + high) / 2 - 0.03, 0.45, "accepted\nrates", ha="center", fontsize=7.5, color=COPPER)
    left.set(xlabel="Candidate rate p", ylim=(0, 1.5), xlim=(0, 1), title="Rates compatible with 7/10",
             xticks=[0, 0.2, 0.6, 1.0])
    left.legend(loc="upper right")
    pred = np.array([.1, .3, .5, .7, .9])
    size = np.array([100, 80, 50, 25, 10])
    events = np.array([12, 20, 25, 15, 7])
    obs = events / size
    lo, hi = wilson(events, size)
    right.plot([0, 1], [0, 1], "--", color=GREY, linewidth=1)
    right.errorbar(pred, obs, yerr=[obs - lo, hi - obs], fmt="o", color=TEAL, capsize=3, markersize=5,
                   elinewidth=1.2)
    for x, y, m in zip(pred, lo, size):
        right.text(x, y - 0.03, f"n={m}", ha="center", va="top", fontsize=7.5)
    right.set(xlabel="Mean predicted risk", ylabel="Observed proportion", xlim=(0, 1), ylim=(0, 1.02),
              title="Five groups, Wilson intervals")
    save(fig, "ch22-wilson")


def panel():
    """Figure 22.3: accuracy, evidence and workload on one probability axis."""
    predicted, outcome = review["simulate"]()
    fig = review["calibration_panel"](predicted, outcome, np.linspace(0, 1, 11), 0.30, figsize=(WIDTH, 5.6))
    for ax in fig.axes:
        ax.grid(axis="y", color=FAINT, linewidth=0.8)
    save(fig, "ch22-panel")


def survival():
    """Figure 22.4: Kaplan-Meier curves with censoring marks and numbers at risk."""
    arms = displays["simulate_trial"]()
    arms = {k: (t, e, {"Standard": COPPER, "Experimental": TEAL}[k], s) for k, (t, e, _, s) in arms.items()}
    fig = displays["survival_plot"](arms, [0, 6, 12, 18, 24, 30], figsize=(WIDTH, 3.7))
    fig.axes[0].grid(axis="y", color=FAINT, linewidth=0.8)
    save(fig, "ch22-survival")


def cohort():
    """Figure 22.5: swimmer plot, waterfall plot and oncoprint."""
    change, months, response_at, progressed = displays["simulate_responses"]()
    matrix, genes = displays["simulate_alterations"]()
    fig = plt.figure(figsize=(WIDTH, 5.5), layout="constrained")
    grid = fig.add_gridspec(2, 2, height_ratios=[1.25, 1])
    displays["swimmer_plot"](months, response_at, progressed, fig.add_subplot(grid[0, 0]))
    displays["waterfall_plot"](change, fig.add_subplot(grid[0, 1]))
    displays["oncoprint"](matrix, genes, fig.add_subplot(grid[1, :]))
    save(fig, "ch22-cohort")


def dashboard():
    """Figure 22.6: the parts of a review dashboard that make a chart traceable."""
    d = Diagram(10, 4.6)
    d.band(0.3, 9.7, 0.3, 4.4, fill="#F4F7F8")
    d.box(5, 3.95, "Statement: unit, population, period, comparison", w=9.0, h=0.5, fill="white", size=7.8)
    d.box(2.75, 2.55, "Chart\n\nestimate, interval, n\ndirect labels, no color-only cues", w=4.5, h=1.75, fill=PALE,
          edge=TEAL)
    d.box(7.4, 2.95, "Table equivalent\ncounts and rates,\nsuppressed cells marked", w=4.2, h=0.95, fill="white")
    d.box(7.4, 1.95, "Text alternative\ndirection, counts, uncertainty", w=4.2, h=0.75, fill="white")
    d.box(5, 0.9, "Provenance strip\ndata through 2026-11-30   |   computed 2026-12-01 06:42   |   page refreshed 2026-12-01 09:15\n"
          "model release r41   |   outcome: 7-day unplanned visit   |   cohort definition v3   |   run id 8c1f",
          w=9.0, h=0.85, fill=SAND, edge=COPPER, size=6.9)
    d.save("ch22-dashboard")


if __name__ == "__main__":
    channels()
    wilson_figure()
    panel()
    survival()
    cohort()
    dashboard()
