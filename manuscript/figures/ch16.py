"""Figures for Chapter 16, Drug Development and Safety Surveillance."""
import numpy as np
from style import (COPPER, FAINT, GREY, INK, NAVY, PALE, SAND, TEAL, Diagram,
                   new_figure, save)


def phases():
    """Figure 16.1: the phases of clinical development, with the question each answers."""
    d = Diagram(10, 3.6)
    steps = [("Phase I", "Is it safe?\nFind a tolerable\ndose.", "tens of\npatients"),
             ("Phase II", "Does it show\nactivity at that\ndose?", "dozens to\nhundreds"),
             ("Phase III", "Is it better than\nstandard care?\nRandomized.", "hundreds to\nthousands"),
             ("Approval &\nPhase IV", "Does it stay safe\nin wide use?\n(surveillance)", "whole exposed\npopulation")]
    boxes = []
    for i, (title, question, n) in enumerate(steps):
        x = 1.3 + i * 2.5
        post = i == 3
        boxes.append(d.box(x, 2.85, title, w=2.0, h=0.85, fill=SAND if post else PALE,
                           edge=COPPER if post else TEAL, bold=True))
        d.note(x, 1.65, question, size=7.3, color=INK)
        d.note(x, 0.72, n, size=7, color=GREY, italic=True)
    for a, b in zip(boxes, boxes[1:]):
        d.arrow(a, b)
    d.note(5, 0.16, "sample size grows; the question moves from safety to activity to benefit to long-term safety",
           size=7, color=GREY)
    d.save("ch16-phases")


def doses():
    """Figure 16.2: a 3+3 dose-escalation path over five dose levels."""
    fig, ax = new_figure(2.5, grid=False)
    levels = [1, 2, 3, 4]
    ax.set(xlim=(0.3, 5.1), ylim=(0.4, 4.9))
    ax.axis("off")
    # escalation path: dose 1 ok, 2 ok, 3 one DLT (expand, ok), 4 two DLTs (stop)
    path_y = {1: 1, 2: 2, 3: 3, 4: 4}
    outcomes = {1: ("0/3", "escalate", TEAL), 2: ("0/3", "escalate", TEAL),
                3: ("1/6", "escalate", TEAL), 4: ("2/6", "too toxic", COPPER)}
    for d_ in levels:
        y = path_y[d_]
        ax.scatter([d_], [y], s=260, color=PALE if outcomes[d_][2] == TEAL else SAND,
                   edgecolor=outcomes[d_][2], linewidth=1.4, zorder=3)
        ax.text(d_, y, f"D{d_}", ha="center", va="center", fontsize=8, fontweight="bold", zorder=4)
        ax.text(d_, y - 0.5, outcomes[d_][0], ha="center", va="center", fontsize=7.5, color=INK)
        ax.text(d_, y + 0.42, outcomes[d_][1], ha="center", va="center", fontsize=7, color=outcomes[d_][2])
    for a, b in zip(levels, levels[1:]):
        ax.annotate("", (b, path_y[b] - 0.2), (a, path_y[a] + 0.2),
                    arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.1))
    ax.annotate("recommended dose: D3\n(highest with <= 1/6 DLTs)", (3, 3.0), (1.7, 4.3),
                ha="center", fontsize=7.3, color=NAVY,
                arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=0.9))
    ax.set_title("A 3+3 escalation (DLTs per patients treated)")
    save(fig, "ch16-doses")


def surveillance():
    """Figure 16.3: the adverse-event surveillance pipeline, from report to signal."""
    d = Diagram(10, 3.4)
    a = d.box(1.4, 2.4, "Spontaneous\nreports\n(e.g. FAERS)", w=2.0, h=1.1, fill=PALE, edge=TEAL)
    b = d.box(4.0, 2.4, "Deduplicate &\nreconcile\nfollow-ups", w=2.0, h=1.1, fill=PALE, edge=TEAL)
    c = d.box(6.6, 2.4, "Disproportion-\nality (ROR)\n2x2 table", w=2.0, h=1.1, fill=PALE, edge=TEAL)
    e = d.box(9.0, 2.4, "Clinical\nadjudication", w=1.7, h=1.1, fill=SAND, edge=COPPER, bold=True)
    for x, y in [(a, b), (b, c), (c, e)]:
        d.arrow(x, y)
    d.note(4.0, 1.5, "receipt date,\ncase id, version", size=7, color=GREY)
    d.note(6.6, 1.5, "a reporting ratio\nis NOT incidence", size=7, color=COPPER, italic=True)
    d.band(0.3, 7.7, 0.35, 0.95, fill="#F4F7F8")
    d.note(4.0, 0.65, "automation ranks and extracts; it never closes or delays a required report",
           size=7.3, color=INK)
    d.note(9.0, 1.4, "a signal is a\nquestion, not\na conclusion", size=7, color=COPPER)
    d.save("ch16-surveillance")


def dilution():
    """Figure 16.4: a reporting ratio changes with the denominator, not the focal count."""
    fig, ax = new_figure(2.9)
    x = np.arange(0, 251)
    ax.plot(x, 8 * 480 / ((92 + x) * 20), color=TEAL, lw=2.2)
    ax.axhline(1, color=INK, linestyle="--", lw=1)
    ax.scatter([0, 100], [8 * 480 / (92 * 20), 1.0], color=COPPER, s=40, zorder=5)
    ax.annotate("start: ROR 2.09", (0, 2.09), (18, 1.95), fontsize=7.5, color=INK,
                arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
    ax.annotate("100 added: ROR 1.00", (100, 1.0), (120, 1.35), fontsize=7.5, color=INK,
                arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
    ax.set(xlabel="Additional reports of OTHER events for the focal product",
           ylabel="Reporting odds ratio", ylim=(0.4, 2.3), xlim=(0, 250))
    ax.set_title("No focal event was added; only the denominator changed")
    save(fig, "ch16-dilution")


if __name__ == "__main__":
    phases()
    doses()
    surveillance()
    dilution()
