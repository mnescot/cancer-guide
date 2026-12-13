"""Figures for Chapter 3, Framing the Clinical Question."""
import numpy as np
from style import (COPPER, FAINT, GREY, NAVY, PALE, SAND, TEAL, Diagram,
                   new_figure, save)


def timeline():
    """Figure 3.1: the clocks of one prediction."""
    fig, ax = new_figure(2.25, grid=False)
    ax.set(xlim=(-34, 196), ylim=(-1.75, 2.1))
    ax.axis("off")
    ax.annotate("", (192, 0), (-30, 0), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.2))
    ax.axvspan(-24, 0, ymin=0.42, ymax=0.52, color=TEAL)
    ax.axvspan(0, 168, ymin=0.42, ymax=0.52, color=COPPER, alpha=0.85)
    for x, label in [(-24, "day -1\n08:00"), (0, "day 0\n08:00"), (168, "day 7\n08:00")]:
        ax.plot([x, x], [-0.22, 0.22], color=NAVY, lw=1.2)
        ax.text(x, -0.38, label, ha="center", va="top", fontsize=7.5, color=GREY)
    ax.text(-12, 0.45, "eligibility\nwindow", ha="center", va="bottom", fontsize=7.5, color=TEAL)
    ax.text(84, 0.45, "outcome window: unplanned acute-care visit", ha="center", va="bottom",
            fontsize=7.5, color=COPPER)
    ax.annotate("prediction time:\nlist is frozen,\nscores computed", (0, 0.24), (0, 1.25), ha="center",
                fontsize=7.5, color=NAVY, arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1))
    ax.annotate("call made\n(the action)", (5, 0.24), (40, 1.3), ha="center", fontsize=7.5, color=NAVY,
                arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1))
    ax.annotate("outcome label\nbecomes known", (168, 0.24), (168, 1.3), ha="center", fontsize=7.5,
                color=NAVY, arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1))
    ax.text(-12, -1.25, "features may use only\ninformation released\nbefore this instant  →",
            ha="center", va="center", fontsize=7.5, color=GREY, style="italic")
    ax.text(84, -1.25, "nothing recorded in this interval may enter the model's inputs",
            ha="center", va="center", fontsize=7.5, color=GREY, style="italic")
    save(fig, "ch03-timeline")


def risk_benefit():
    """Figure 3.2: ranking by risk and ranking by benefit choose different people."""
    names = ["A", "B", "C", "D"]
    usual = np.array([0.50, 0.20, 0.32, 0.18])
    called = np.array([0.49, 0.10, 0.30, 0.11])
    fig, (left, right) = new_figure(2.7, ncols=2)
    x = np.arange(4)
    left.bar(x - 0.19, usual, 0.36, color=NAVY, label="usual care")
    left.bar(x + 0.19, called, 0.36, color="#7FBFB4", edgecolor=NAVY, linewidth=0.6, label="with a call")
    left.set(xticks=x, xticklabels=names, ylabel="Probability of an unplanned visit", ylim=(0, 0.6),
             title="Risk under each action")
    left.legend(loc="upper right")
    colors = [FAINT, COPPER, FAINT, COPPER]
    right.bar(x, usual - called, 0.55, color=colors, edgecolor=NAVY, linewidth=0.8)
    for i, v in enumerate(usual - called):
        right.text(i, v + 0.004, f"{v:.2f}", ha="center", fontsize=8)
    right.set(xticks=x, xticklabels=names, ylabel="Expected visits averted by calling", ylim=(0, 0.13),
              title="Benefit of the call")
    right.annotate("highest\nrisk,\nsmallest\nbenefit", (0, 0.024), (0, 0.05), ha="center", fontsize=7.5,
                   color=GREY, arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
    save(fig, "ch03-risk-benefit")


def partition():
    """Figure 3.3: four groups when two lists are compared on one roster."""
    d = Diagram(10, 4.3)
    d.note(5, 4.05, "Everyone on the frozen 08:00 roster", bold=True, color=NAVY, size=8.5)
    d.band(0.3, 9.7, 0.25, 3.75, fill="#F4F7F8")
    d.box(2.2, 2.75, "Both lists\n\ncontributes equally\nto both capture totals", w=3.3, h=1.55, fill=PALE)
    d.box(5.95, 2.75, "Candidate list only\n\nevents here count\nFOR the candidate", w=3.3, h=1.55, fill=SAND,
          edge=COPPER)
    d.box(2.2, 1.0, "Staff list only\n\nevents here count\nFOR current practice", w=3.3, h=1.1, fill=SAND,
          edge=COPPER)
    d.box(5.95, 1.0, "Neither list\n\nshared blind spot:\nsample and review", w=3.3, h=1.1, fill="white")
    d.note(8.7, 2.75, "discordant\ngroups carry\nthe whole\ndifference", color=COPPER, size=7.5)
    d.note(8.7, 1.0, "includes\npeople who\ncould not\nbe scored", size=7.5)
    d.save("ch03-partition")


def ladder():
    """Figure 3.4: stages of evidence for a decision-support service."""
    d = Diagram(10, 3.2)
    steps = [("Retrospective\nreplay", "Would the list have\ncontained the events?\n\nNo patient contact"),
             ("Silent\nprospective run", "Does it work on time,\non live data, for\nevery group?\n\nScores hidden"),
             ("Early live\nevaluation", "Can staff use it,\ncorrect it and\ntrust it safely?\n\nSmall scale"),
             ("Comparative\nstudy", "Do outcomes improve\ncompared with\ncurrent practice?\n\nRandomize if possible")]
    boxes = []
    for i, (title, text) in enumerate(steps):
        x = 1.3 + i * 2.47
        boxes.append(d.box(x, 2.55, title, w=2.05, h=0.8, fill=PALE if i < 2 else SAND,
                           edge=TEAL if i < 2 else COPPER, bold=True))
        d.note(x, 1.15, text, size=7.2)
    for a, b in zip(boxes, boxes[1:]):
        d.arrow(a, b)
    d.note(2.53, 0.15, "evidence about prediction", color=TEAL, bold=True)
    d.note(7.47, 0.15, "evidence about people and outcomes", color=COPPER, bold=True)
    d.save("ch03-ladder")


if __name__ == "__main__":
    timeline()
    risk_benefit()
    partition()
    ladder()
