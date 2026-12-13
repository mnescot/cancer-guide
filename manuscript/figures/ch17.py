"""Figures for Chapter 17, Precision Oncology and Clinical Decision Support."""
import numpy as np
from style import (COPPER, FAINT, GREY, NAVY, PALE, SAND, TEAL, Diagram,
                   new_figure, save)


def pipeline():
    """Figure 17.1: from a signed report to a tumor board decision record."""
    d = Diagram(10, 4.7)
    d.band(0.2, 9.8, 2.45, 4.55, fill="#F4F7F8", label="Software prepares")
    d.band(0.2, 9.8, 0.2, 2.2, fill=SAND, label="People decide")
    steps = [("Signed\nvariant report", "identity, specimen,\nassay limits"),
             ("Normalize", "gene, alteration,\ndisease concept"),
             ("Scoped\nretrieval", "disease, validity,\nknowledge-base\nrelease"),
             ("Evidence\npacket", "verbatim sources,\ncited draft,\nexclusions")]
    boxes = []
    for i, (title, text) in enumerate(steps):
        x = 1.35 + i * 2.43
        boxes.append(d.box(x, 3.75, title, w=1.9, h=0.7, fill=PALE, edge=TEAL, bold=True))
        d.note(x, 3.0, text, size=6.8)
    for a, b in zip(boxes, boxes[1:]):
        d.arrow(a, b)
    board = d.box(8.64, 1.2, "Molecular\ntumor board", w=1.9, h=0.8, fill="white", edge=COPPER, bold=True)
    record = d.box(5.3, 1.2, "Decision record\n(what was shown,\nwho decided, why)", w=2.5, h=0.95,
                   fill="white", edge=COPPER)
    fix = d.box(1.9, 1.2, "Corrections and\nknowledge updates", w=2.4, h=0.8, fill="white", edge=COPPER)
    d.ax.annotate("", (9.5, 1.62), (9.5, 3.38), arrowprops=dict(arrowstyle="-|>", color="#102A40", lw=1.1))
    d.arrow(board, record)
    d.arrow(record, fix, dashed=True)
    d.note(5.0, 0.42, "a correction marks dependent packets stale and triggers re-review; "
           "it never rewrites the record", size=7, italic=True)
    d.save("ch17-pipeline")


def validity():
    """Figure 17.2: half-open validity periods and three kinds of answer."""
    fig, ax = new_figure(2.6, grid=False)
    rows = [("A  (marker M1, disease H2)", 2, 6, FAINT, GREY),
            ("B  (marker M1, disease H1)", 2, 4, TEAL, TEAL),
            ("C  (marker M1, disease H1)", 3, 6, TEAL, TEAL)]
    for i, (label, begin, end, fill, edge) in enumerate(rows):
        y = 2 - i
        ax.barh(y, end - begin, left=begin, height=0.42, color=fill, edgecolor=NAVY, linewidth=0.8)
        ax.plot(begin, y, "o", color=NAVY, ms=5)
        ax.plot(end, y, "o", mfc="white", mec=NAVY, ms=5)
        ax.text(1.85, y, label, ha="right", va="center", fontsize=7.5)
    for x, text in [(3, "period 3:\nB and C"), (4, "period 4:\nC only"), (6, "period 6:\nno match")]:
        ax.axvline(x, color=COPPER, linestyle="--", linewidth=1)
        ax.text(x + 0.06, 2.95, text, ha="left", va="center", fontsize=7.2, color=COPPER)
    ax.text(7.55, 1.0, "period unknown:\nthe question cannot\nbe evaluated\n(not the same as\n\"no match\")", ha="center",
            va="center", fontsize=7.2, color=GREY, style="italic")
    ax.text(4.0, -0.75, "filled dot: first valid period          open dot: first period that is no longer valid",
            ha="center", fontsize=7, color=GREY, bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
    ax.set(xlim=(-1.6, 8.6), ylim=(-1.0, 3.4), yticks=[], xticks=range(1, 8), xlabel="Knowledge-base period")
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_bounds(1, 7)
    save(fig, "ch17-validity")


def reliability():
    """Figure 17.3: stage success multiplies; where three points help most."""
    names = ["link\nspecimen", "normalize\nfinding", "retrieve\nevidence", "preserve\nqualifiers"]
    p = np.array([0.98, 0.97, 0.90, 0.95])
    cumulative = np.cumprod(p)
    gain = [np.prod(np.where(np.arange(4) == i, np.minimum(1, p + 0.03), p)) - cumulative[-1] for i in range(4)]
    fig, (left, right) = new_figure(2.6, ncols=2)
    x = np.arange(4)
    left.bar(x, cumulative - 0.6, 0.6, bottom=0.6, color=PALE, edgecolor=NAVY, linewidth=0.8)
    for i, (c, q) in enumerate(zip(cumulative, p)):
        left.text(i, c + 0.012, f"{c:.3f}", ha="center", fontsize=7.5)
        left.text(i, 0.63, f"stage\n{q:.2f}", ha="center", fontsize=7, color=GREY)
    left.set(xticks=x, xticklabels=names, ylim=(0.6, 1.02), ylabel="Cases still correct",
             title="Correct through each stage")
    right.bar(x, 100 * np.array(gain), 0.6, color=[SAND, FAINT, COPPER, FAINT], edgecolor=NAVY, linewidth=0.8)
    for i, g in enumerate(gain):
        right.text(i, 100 * g + 0.06, f"{100 * g:.1f}", ha="center", fontsize=7.5)
    right.set(xticks=x, xticklabels=names, ylim=(0, 3.3), ylabel="End-to-end gain (points)",
              title="Effect of +3 points at one stage")
    for ax in (left, right):
        ax.tick_params(axis="x", labelsize=7)
    save(fig, "ch17-reliability")


def reliance():
    """Figure 17.4: paired answers before and after seeing a draft."""
    d = Diagram(10, 3.6)
    d.note(1.6, 3.35, "Before the draft", bold=True, color=NAVY, size=8.5)
    d.note(7.6, 3.35, "After the draft", bold=True, color=NAVY, size=8.5)
    right0 = d.box(1.6, 2.4, "80 correct", w=2.2, h=1.0, fill=PALE, edge=TEAL, bold=True)
    wrong0 = d.box(1.6, 0.85, "20 incorrect", w=2.2, h=0.7, fill=SAND, edge=COPPER, bold=True)
    kept = d.box(7.6, 2.8, "72 still correct", w=4.4, h=0.5, fill=PALE, edge=TEAL)
    harmed = d.box(7.6, 2.1, "8 now incorrect: harmful reliance, 8/80 = 10%", w=4.4, h=0.5, fill=SAND,
                   edge=COPPER, size=7.5)
    helped = d.box(7.6, 1.2, "12 now correct: helpful reliance, 12/20 = 60%", w=4.4, h=0.5, fill=PALE,
                   edge=TEAL, size=7.5)
    stuck = d.box(7.6, 0.5, "8 still incorrect", w=4.4, h=0.5, fill=SAND, edge=COPPER)
    d.arrow(right0, kept)
    d.arrow(right0, harmed, color=COPPER)
    d.arrow(wrong0, helped, color=TEAL)
    d.arrow(wrong0, stuck)
    d.save("ch17-reliance")


if __name__ == "__main__":
    pipeline()
    validity()
    reliability()
    reliance()
