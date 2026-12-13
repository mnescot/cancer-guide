"""Figures for Chapter 7, Survival Analysis and Competing Risks."""
import numpy as np
from style import (COPPER, FAINT, GREY, INK, NAVY, PALE, SAND, TEAL, Diagram,
                   curves, new_figure, save)

# (calendar month of entry, months of follow-up, how follow-up ended)
PEOPLE = [(0.0, 1, "D"), (1.0, 2, "R"), (3.0, 2, "C"), (0.5, 3, "R"), (0.0, 4, "C")]
MARK = {"R": ("o", COPPER, "relapse"), "D": ("s", NAVY, "death without relapse"), "C": ("|", GREY, "censored")}


def followup():
    """Figure 7.1: the same five people in calendar time and in time since entry."""
    fig, (left, right) = new_figure(2.7, ncols=2, grid=False, sharey=True)
    for i, (start, length, kind) in enumerate(PEOPLE):
        y = 5 - i
        marker, color, _ = MARK[kind]
        for ax, x0 in ((left, start), (right, 0)):
            ax.plot([x0, x0 + length], [y, y], color=TEAL, lw=2)
            ax.plot(x0 + length, y, marker, color=color, ms=9 if kind == "C" else 6, mew=1.8,
                    markerfacecolor="white" if kind == "C" else color)
    left.axvline(5, color=INK, lw=1, linestyle="--")
    left.text(4.9, 5.55, "data cutoff", ha="right", fontsize=7.5, color=INK)
    left.annotate("still event free\nat the cutoff", (5, 3), (5.25, 3.75), fontsize=7, color=GREY, va="center")
    left.annotate("moved away: lost\nto follow-up", (4, 1), (5.25, 1.0), fontsize=7, color=GREY, va="center")
    left.set(xlim=(-0.3, 7.4), ylim=(0.3, 5.9), yticks=range(1, 6), yticklabels=[f"P{i}" for i in range(5, 0, -1)],
             xlabel="Calendar time (months since study opened)", title="As it happened")
    right.set(xlim=(-0.2, 4.6), xlabel="Months since each person's entry", title="As it is analyzed")
    for kind in "RDC":
        marker, color, name = MARK[kind]
        right.plot([], [], marker, color=color, ms=9 if kind == "C" else 6, mew=1.8, linestyle="none",
                   markerfacecolor="white" if kind == "C" else color, label=name)
    right.legend(loc="upper right", fontsize=7, handletextpad=0.3, borderaxespad=0.1)
    save(fig, "ch07-followup")


def km():
    """Figure 7.2: Kaplan-Meier curve for the ten-person example."""
    fig, ax = new_figure(3.0)
    ax.step([0, 1, 2, 3], [1, 0.8, 0.64, 0.64], where="post", color=TEAL, label="Kaplan-Meier estimate")
    ax.step([0, 1, 2, 3], [1, 0.8, 0.7, 0.7], where="post", color=COPPER, linestyle="--",
            label="Naive: censored people counted as relapse-free")
    ax.plot([1.5] * 3, [0.8] * 3, "|", color=INK, ms=9, mew=1.4)
    ax.plot([3], [0.64], "|", color=INK, ms=9, mew=1.4)
    ax.annotate("three people censored\nbetween months 1 and 2", (1.5, 0.81), (1.55, 0.93), fontsize=7.5, color=GREY,
                ha="center")
    ax.annotate("8/10 = 0.80", (1, 0.8), (0.42, 0.74), fontsize=7.5, color=GREY)
    ax.annotate("0.80 × 4/5 = 0.64", (2, 0.64), (2.08, 0.58), fontsize=7.5, color=GREY)
    for x, n in [(0, 10), (1, 10), (2, 5), (3, 4)]:
        ax.text(x + 0.04, 0.325, str(n), ha="left", fontsize=8, color=INK)
    ax.text(0.04, 0.385, "Number at risk just before each time (the risk set):", fontsize=7.5, color=GREY)
    ax.set(xlim=(-0.05, 3.3), ylim=(0.3, 1.02), xticks=[0, 1, 2, 3], xlabel="Months from entry",
           ylabel="Probability of remaining relapse-free")
    ax.legend(loc="lower left", bbox_to_anchor=(0.0, 0.18))
    save(fig, "ch07-km")


def states():
    """Figure 7.3: competing risks as three states."""
    d = Diagram(10, 3.3)
    free = d.box(2.0, 1.65, "Alive and\nrelapse-free", w=2.4, h=1.0, fill=PALE, edge=TEAL, bold=True)
    rel = d.box(7.2, 2.55, "Relapse\n(event of interest)", w=2.8, h=0.9, fill=SAND, edge=COPPER, bold=True)
    dead = d.box(7.2, 0.75, "Death without relapse\n(competing event)", w=2.8, h=0.9, bold=True)
    d.arrow(free, rel)
    d.arrow(free, dead)
    d.note(4.45, 2.55, "cause-specific\nhazard of relapse", size=7.5)
    d.note(4.45, 0.72, "cause-specific\nhazard of death", size=7.5)
    d.note(2.0, 2.65, "probability here: S(t)", color=TEAL, bold=True)
    d.note(9.25, 2.55, "F₁(t)", color=COPPER, bold=True, size=8.5)
    d.note(9.25, 0.75, "F₂(t)", color=NAVY, bold=True, size=8.5)
    d.note(2.0, 0.55, "Censoring is not a state:\nit only stops us watching.", italic=True)
    d.note(5.0, 3.12, "At every time t:   S(t) + F₁(t) + F₂(t) = 1", color=NAVY, bold=True, size=8.5)
    d.save("ch07-states")


def cif():
    """Figure 7.4: 1 - KM overstates relapse; cumulative incidence curves can cross."""
    fig, (left, right) = new_figure(2.9, ncols=2)
    t = np.linspace(0, 24, 200)
    a, b = 0.04, 0.06
    curves(left, t, [(1 - np.exp(-a * t), "1 − Kaplan-Meier (deaths censored)"),
                     (a / (a + b) * (1 - np.exp(-(a + b) * t)), "Cumulative incidence of relapse")], "upper left")
    left.plot([10, 10], [0.330, 0.253], "o", color=INK, ms=3.5)
    left.annotate("0.330", (10, 0.330), (6.2, 0.37), fontsize=7.5, color=GREY)
    left.annotate("0.253", (10, 0.253), (10.8, 0.2), fontsize=7.5, color=GREY)
    left.set(xlabel="Months from entry", ylabel="Probability of relapse", xlim=(0, 24), ylim=(0, 0.75),
             title="One cohort, two estimands")
    t = np.linspace(0, 36, 200)
    curves(right, t, [(a / (a + b) * (1 - np.exp(-(a + b) * t)), f"Group {i}: hazards {a} and {b}")
                      for i, (a, b) in enumerate([(0.03, 0.01), (0.04, 0.12)], start=1)], "upper left")
    right.set(xlabel="Months from entry", xlim=(0, 36), ylim=(0, 0.75), title="Two cohorts, crossing curves")
    save(fig, "ch07-cif")


def immortal():
    """Figure 7.5: immortal time and the landmark that removes it."""
    fig, ax = new_figure(2.6, grid=False)
    ax.set(xlim=(-0.6, 13.2), ylim=(0.2, 4.6), yticks=[], xlabel="Months from start of treatment",
           xticks=range(0, 13, 3))
    ax.spines["left"].set_visible(False)
    # A responder: response at 5, death at 11.
    ax.plot([0, 5], [3.5, 3.5], color=COPPER, lw=5, solid_capstyle="butt")
    ax.plot([5, 11], [3.5, 3.5], color=TEAL, lw=5, solid_capstyle="butt")
    ax.plot(11, 3.5, "x", color=INK, ms=7, mew=1.6)
    ax.plot(5, 3.5, "v", color=INK, ms=6)
    ax.text(2.5, 3.85, "immortal time: must be alive\nto be called a responder", ha="center", fontsize=7.5,
            color=COPPER)
    ax.text(5.2, 3.2, "response observed", fontsize=7.5, color=INK, va="top")
    ax.text(11.25, 3.5, "death", fontsize=7.5, va="center")
    # A patient who dies at 2 before any response could be seen.
    ax.plot([0, 2], [1.9, 1.9], color=NAVY, lw=5, solid_capstyle="butt")
    ax.plot(2, 1.9, "x", color=INK, ms=7, mew=1.6)
    ax.text(0, 2.2, "death at month 2: a \"non-responder\" by default", fontsize=7.5, va="bottom")
    ax.axvline(3, color=INK, lw=1, linestyle="--", ymax=0.36)
    ax.text(3.25, 0.42, "landmark at month 3: classify by what is known here,\nanalyze only those still alive,"
            " start the clock here", fontsize=7.5, color=INK, ha="left", va="bottom",
            bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
    save(fig, "ch07-immortal")


if __name__ == "__main__":
    followup()
    km()
    states()
    cif()
    immortal()
