"""Figures for Chapter 20, Clinical Trials and Causal Evidence."""
import numpy as np
from style import (COPPER, FAINT, GREY, INK, NAVY, PALE, SAND, TEAL, Diagram,
                   curves, new_figure, save)


def randomization():
    """Figure 20.1: why randomization works, as a conceptual diagram."""
    d = Diagram(10, 4.2)
    pop = d.box(1.4, 2.1, "Eligible\npatients", w=1.9, h=1.1, fill=PALE, edge=NAVY, bold=True)
    coin = d.box(3.9, 2.1, "Randomize", w=1.6, h=0.9, fill=SAND, edge=COPPER, bold=True)
    a = d.box(6.6, 3.2, "Arm A\n(new treatment)", w=2.3, h=0.9, fill="white", edge=TEAL)
    b = d.box(6.6, 1.0, "Arm B\n(control)", w=2.3, h=0.9, fill="white", edge=TEAL)
    d.arrow(pop, coin)
    d.arrow(coin, a)
    d.arrow(coin, b)
    d.note(9.1, 3.2, "measured and\nunmeasured\nfactors balanced", size=7.1, color=TEAL)
    d.note(9.1, 1.0, "in expectation", size=7.1, color=GREY, italic=True)
    d.band(0.3, 5.0, 0.3, 1.25, fill="#F4F7F8")
    d.note(2.65, 0.78, "the coin ignores the patient, so arm no longer\n"
                       "carries information about prognosis", size=7.2, color=INK)
    d.save("ch20-randomization")


def confounding():
    """Figure 20.2: a confounder opens a non-causal path from treatment to outcome."""
    d = Diagram(10, 3.0)
    t = d.box(2.3, 1.0, "Treatment", w=2.1, h=0.8, fill=PALE, edge=TEAL)
    y = d.box(7.7, 1.0, "Outcome", w=2.1, h=0.8, fill=PALE, edge=TEAL)
    c = d.box(5.0, 2.4, "Disease\nseverity", w=2.1, h=0.9, fill=SAND, edge=COPPER, bold=True)
    d.arrow(t, y, "causal effect\n(what we want)", color=TEAL)
    d.arrow(c, t, color=COPPER)
    d.arrow(c, y, color=COPPER)
    d.note(5.0, 0.35, "severity drives BOTH treatment choice and outcome: a back-door path",
           size=7.4, color=COPPER)
    d.save("ch20-confounding")


def immortal():
    """Figure 20.3: immortal time from a mis-aligned start of follow-up."""
    fig, ax = new_figure(2.4, grid=False)
    ax.set(xlim=(-1, 15), ylim=(-0.2, 2.4))
    ax.axis("off")
    # a treated patient's timeline
    ax.annotate("", (14, 1.7), (0, 1.7), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.1))
    ax.plot([0, 0], [1.55, 1.85], color=NAVY, lw=1.1)
    ax.plot([6, 6], [1.55, 1.85], color=NAVY, lw=1.1)
    ax.text(0, 2.05, "eligible\n(referral)", ha="center", fontsize=7.2, color=INK)
    ax.text(6, 2.05, "treatment\nstarts", ha="center", fontsize=7.2, color=INK)
    ax.plot([0, 6], [1.7, 1.7], color=COPPER, lw=6, alpha=.5, solid_capstyle="butt")
    ax.text(3, 1.4, "'immortal' time: patient MUST survive\nto start, or is never called treated",
            ha="center", va="top", fontsize=7.2, color=COPPER)
    # the fix
    ax.annotate("", (14, 0.5), (0, 0.5), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.1))
    ax.plot([6, 6], [0.35, 0.65], color=TEAL, lw=1.4)
    ax.text(6, 0.18, "time zero = start of treatment (aligned)", ha="center", fontsize=7.2, color=TEAL)
    ax.scatter([6], [0.5], color=TEAL, zorder=5, s=28)
    ax.text(-0.6, 1.7, "biased", ha="right", va="center", fontsize=7.5, color=COPPER, fontweight="bold")
    ax.text(-0.6, 0.5, "aligned", ha="right", va="center", fontsize=7.5, color=TEAL, fontweight="bold")
    save(fig, "ch20-immortal")


def standardize():
    """Figure 20.4: standardized risk of each strategy across target populations."""
    x = np.linspace(0, 1, 201)
    fig, ax = new_figure(2.9)
    curves(ax, x, [(100 * (0.10 + 0.40 * x), "Strategy A, standardized"),
                   (100 * (0.05 + 0.35 * x), "Strategy B, standardized")], loc="upper left")
    ax.scatter([0.2, 0.8], [18, 33], color=[TEAL, COPPER], s=46, zorder=5)
    ax.annotate("crude A (18%)", (0.2, 18), (0.28, 8), fontsize=7.3, color=INK,
                arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
    ax.annotate("crude B (33%)", (0.8, 33), (0.5, 44), fontsize=7.3, color=INK,
                arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
    ax.axvline(0.5, color=GREY, lw=0.8, ls=":")
    ax.text(0.5, 2, "50/50 target", ha="center", fontsize=7, color=GREY)
    ax.set(xlabel="Fraction of the target population in the higher-risk stratum",
           ylabel="Event risk (%)", xlim=(0, 1), ylim=(0, 54))
    save(fig, "ch20-standardize")


if __name__ == "__main__":
    randomization()
    confounding()
    immortal()
    standardize()
