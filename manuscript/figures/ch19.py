"""Figures for Chapter 19, Hematologic Malignancies and Cellular Therapy."""
import numpy as np
from matplotlib.patches import Ellipse
from style import (COPPER, FAINT, GREY, NAVY, PALE, SAND, TEAL, Diagram,
                   new_figure, save)


def timeline():
    """Figure 19.1: the clocks of a CAR T-cell therapy episode."""
    fig, ax = new_figure(2.5, grid=False)
    ax.set(xlim=(-50, 36), ylim=(-2.0, 2.5))
    ax.axis("off")
    ax.annotate("", (35, 0), (-48, 0), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.2))
    marks = [(-42, "referral and\neligibility", False), (-33, "cell collection\n(apheresis)", True),
             (-5, "lymphodepletion", False), (0, "infusion\n(day 0)", True),
             (28, "first response\nassessment", True)]
    for x, label, up in marks:
        ax.plot([x, x], [-0.18, 0.18], color=NAVY, lw=1.2)
        ax.text(x, 1.05 if up else -0.35, label, ha="center", va="bottom" if up else "top", fontsize=7.2,
                color=NAVY)
        if up:
            ax.plot([x, x], [0.18, 1.0], color=NAVY, lw=0.6)
    ax.axvspan(-33, -5, ymin=0.42, ymax=0.47, color=GREY, alpha=0.5)
    ax.text(-19, 0.2, "manufacturing; bridging therapy", ha="center", va="bottom", fontsize=7, color=GREY)
    ax.axvspan(1, 14, ymin=0.47, ymax=0.55, color=COPPER, alpha=0.85)
    ax.axvspan(3, 21, ymin=0.36, ymax=0.43, color=TEAL)
    ax.text(7.5, 0.55, "CRS window", ha="center", va="bottom", fontsize=7, color=COPPER)
    ax.text(12, -0.42, "ICANS window", ha="center", va="top", fontsize=7, color=TEAL)
    ax.text(-20, -1.6, "a cohort indexed at infusion contains no one who was referred or\n"
            "collected but never infused: those people left before the clock started",
            ha="center", va="center", fontsize=7.2, color=GREY, style="italic")
    ax.text(18, 2.1, "days relative to infusion (illustrative, not a protocol)", ha="center", fontsize=7, color=GREY)
    save(fig, "ch19-timeline")


def flow():
    """Figure 19.2: a synthetic two-marker flow cytometry plot with a rare population."""
    rng = np.random.default_rng(19)
    normal = rng.multivariate_normal([2.0, 1.2], [[0.10, 0.02], [0.02, 0.12]], 6000)
    mature = rng.multivariate_normal([3.3, 3.2], [[0.12, 0.05], [0.05, 0.10]], 3990)
    rare = rng.multivariate_normal([1.3, 3.4], [[0.03, 0.0], [0.0, 0.03]], 10)
    fig, ax = new_figure(2.9, grid=False, width=4.2)
    for pts, color, size, alpha in [(normal, GREY, 1.5, 0.25), (mature, NAVY, 1.5, 0.25), (rare, COPPER, 14, 1)]:
        ax.scatter(pts[:, 0], pts[:, 1], s=size, color=color, alpha=alpha, linewidths=0, rasterized=True)
    ax.add_patch(Ellipse((1.3, 3.4), 0.95, 0.95, fill=False, edgecolor=COPPER, linewidth=1.3, linestyle="--"))
    ax.annotate("gate: 10 of 10,000 events\n(0.1%, synthetic)", (1.55, 3.85), (0.25, 4.75), fontsize=7.5,
                color=COPPER, arrowprops=dict(arrowstyle="-", color=COPPER, lw=0.8), va="center")
    ax.set(xlabel="Marker 1 fluorescence (log scale, arbitrary units)",
           ylabel="Marker 2 fluorescence (log scale)", xlim=(0, 5), ylim=(0, 5.2))
    save(fig, "ch19-flow")


def multistate():
    """Figure 19.3: three states and the two paths to remission at visit two."""
    d = Diagram(10, 3.6)
    rem = d.box(1.6, 2.5, "Remission", w=1.8, h=0.8, fill=PALE, edge=TEAL, bold=True)
    rel = d.box(1.6, 0.75, "Relapse", w=1.8, h=0.8, fill=SAND, edge=COPPER, bold=True)
    dead = d.box(4.6, 1.62, "Death", w=1.4, h=0.8, fill="white", bold=True)
    d.arrow((1.35, 2.5, 1.8, 0.8), (1.35, 0.75, 1.8, 0.8))
    d.arrow((1.85, 0.75, 1.8, 0.8), (1.85, 2.5, 1.8, 0.8))
    d.note(0.85, 1.62, "0.15", size=7.5)
    d.note(2.3, 1.62, "0.20", size=7.5)
    d.arrow(rem, dead, "0.05")
    d.arrow(rel, dead)
    d.note(3.45, 0.82, "0.15", size=7.5)
    d.note(1.6, 3.15, "stays: 0.80", size=7.5)
    d.note(1.6, 0.12, "stays: 0.65", size=7.5)
    d.note(7.75, 3.3, "Two ways to be in remission at visit 2", bold=True, color=NAVY, size=8)
    for y, mid, fill, edge, text in [(2.45, "Remission", PALE, TEAL, "0.80 × 0.80 = 0.64"),
                                     (1.25, "Relapse", SAND, COPPER, "0.15 × 0.20 = 0.03")]:
        a = d.box(6.2, y, "Remission", w=1.05, h=0.5, fill=PALE, edge=TEAL, size=6.8)
        b = d.box(7.75, y, mid, w=1.05, h=0.5, fill=fill, edge=edge, size=6.8)
        c = d.box(9.3, y, "Remission", w=1.05, h=0.5, fill=PALE, edge=TEAL, size=6.8)
        d.arrow(a, b)
        d.arrow(b, c)
        d.note(7.75, y - 0.48, text, size=7.5)
    d.note(6.2, 2.92, "visit 0", size=6.8)
    d.note(7.75, 2.92, "unobserved", size=6.8, italic=True)
    d.note(9.3, 2.92, "visit 2", size=6.8)
    d.note(7.75, 0.2, "occupancy 0.67; observed in remission\nat both visits says nothing about the middle",
           size=7.2, italic=True)
    d.save("ch19-multistate")


def observation():
    """Figure 19.4: the same last value reached by two measurement patterns."""
    fig, (left, right) = new_figure(2.4, ncols=2, sharey=True)
    routine_t, routine_v = [0, 24, 48, 72], [0.9, 1.0, 1.1, 1.6]
    worried_t = [0, 24, 48, 60, 62, 64, 66, 69, 72]
    worried_v = [0.9, 1.0, 1.1, 1.3, 1.35, 1.4, 1.5, 1.55, 1.6]
    for ax, t, v, title, color, marker in [(left, routine_t, routine_v, "Routine morning draws", TEAL, "o"),
                                           (right, worried_t, worried_v, "Six draws in 12 hours", COPPER, "s")]:
        ax.plot(t, v, color=color, marker=marker, ms=4.5, linewidth=1.2)
        ax.set(xlabel="Hours since infusion", xticks=[0, 24, 48, 72], title=title, ylim=(0.7, 1.85))
        for x in t:
            ax.plot([x, x], [0.7, 0.76], color=color, linewidth=1.2)
    left.set_ylabel("Laboratory value\n(arbitrary units)")
    right.text(36, 1.72, "same latest value; the extra\ndraws record staff concern", fontsize=7, color=GREY,
               ha="center", va="center")
    save(fig, "ch19-observation")


def alerts():
    """Figure 19.5: counting events and alerts, and one alert before two onsets."""
    fig, (top, bottom) = new_figure(3.0, nrows=2, grid=False, height_ratios=[1.25, 1])
    hours, onsets = [1, 2, 3, 15, 32, 33], [5, 21, 48]
    for e in onsets:
        top.axvspan(e - 6, e, color=PALE)
        top.axvline(e, color=COPPER, linewidth=1.6)
        top.text(e + 0.4, 0.78, f"onset\n{e} h", fontsize=7, color=COPPER, va="center")
    for t in hours:
        matched = any(e - 6 <= t < e for e in onsets)
        top.plot(t, 0.3, marker="v", ms=7, color=NAVY if matched else "white", mec=NAVY)
    top.text(2, -0.12, "3 alerts,\n1 event", ha="center", fontsize=7, color=GREY)
    top.text(15, -0.12, "covers\n21 h onset", ha="center", fontsize=7, color=GREY)
    top.text(32.5, -0.12, "unmatched\n(workload)", ha="center", fontsize=7, color=GREY)
    top.text(45, 0.3, "no alert:\nmissed", ha="center", va="center", fontsize=7, color=GREY)
    top.set(xlim=(-2, 54), ylim=(-0.45, 1.05), yticks=[], xticks=[0, 12, 24, 36, 48],
            title="Six alerts, three onsets, six-hour window")
    bottom.axvspan(-1, 5, ymin=0.5, ymax=0.9, color=PALE)
    bottom.axvspan(2, 8, ymin=0.1, ymax=0.5, color=SAND)
    for e in (5, 8):
        bottom.axvline(e, color=COPPER, linewidth=1.6)
    bottom.plot(4, 0.5, marker="v", ms=8, color=NAVY)
    bottom.text(10, 0.5, "one alert at hour 4 lies in both windows:\nany-alert rule: 2 of 2 events covered\n"
                "one-to-one rule: 1 of 2", fontsize=7.2, color=NAVY, va="center")
    bottom.set(xlim=(-2, 54), ylim=(0, 1), yticks=[], xticks=[0, 4, 5, 8, 12], xlabel="Hour",
               title="Overlapping windows")
    for ax in (top, bottom):
        ax.spines["left"].set_visible(False)
        ax.title.set_fontsize(8)
    save(fig, "ch19-alerts")


if __name__ == "__main__":
    timeline()
    flow()
    multistate()
    observation()
    alerts()
