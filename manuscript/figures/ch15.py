"""Figures for Chapter 15, AI for Drug Discovery."""
import contextlib
import io
import runpy
from pathlib import Path

import numpy as np
from style import (COPPER, FAINT, GREY, INK, NAVY, PALE, SAND, TEAL, Diagram,
                   curves, new_figure, save)

COMPANION = Path(__file__).resolve().parents[2] / "companion" / "ch15"


def pipeline():
    """Figure 15.1: stages of discovery, the evidence each produces, and where models help."""
    d = Diagram(10, 4.4)
    stages = [("Target\nidentification\nand validation", "Is this protein a\ncause of the disease,\nand can it be drugged?",
               "omics, genetics,\nknowledge graphs"),
              ("Hit\nfinding", "Which molecules\nbind or modulate\nthe target at all?", "virtual screening,\ndocking, structure\nprediction"),
              ("Lead\noptimization", "Can potency, selectivity\nand drug-like properties\nbe improved together?",
               "property prediction\n(QSAR), generative\ndesign"),
              ("Preclinical\ndevelopment", "Is the candidate safe\nand active enough\nto test in people?", "toxicity and\nexposure models"),
              ("Clinical\ntrials", "Does it help\npatients?\n(Chapter 16)", "trial design\nand operations")]
    boxes = []
    for i, (title, question, tools) in enumerate(stages):
        x = 1.05 + i * 1.975
        clinical = i == 4
        boxes.append(d.box(x, 3.55, title, w=1.7, h=1.05, fill=SAND if clinical else PALE,
                           edge=COPPER if clinical else TEAL, bold=True, size=7.6))
        d.note(x, 2.3, question, size=6.9, color=INK)
        d.note(x, 1.0, tools, size=6.9, color=TEAL if not clinical else COPPER, italic=True)
    for a, b in zip(boxes, boxes[1:]):
        d.arrow(a, b)
    d.ax.plot([0.2, 9.8], [1.62, 1.62], color=FAINT, lw=1)
    d.note(0.2, 2.86, "question answered", size=6.8, ha="left", bold=True)
    d.note(0.2, 1.47, "where models are used", size=6.8, ha="left", bold=True)
    d.ax.annotate("", (9.8, 0.3), (0.2, 0.3), arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1))
    d.note(5, 0.14, "fewer candidates, more expensive experiments, stronger evidence per candidate", size=7)
    d.save("ch15-pipeline")


def representations():
    """Figure 15.2: one molecule as a string, a graph and a fingerprint."""
    fig, (a, b, c) = new_figure(2.5, ncols=3, grid=False, width_ratios=[0.8, 1.25, 1.1])
    for ax in (a, b, c):
        ax.set(xlim=(0, 4), ylim=(0, 4))
        ax.axis("off")
    a.set_title("SMILES string")
    a.text(2, 2.5, "CC(=O)O", ha="center", va="center", fontsize=15, family="DejaVu Sans Mono", color=NAVY)
    a.text(2, 1.0, "atoms in reading order;\nbranches in parentheses;\n'=' marks a double bond", ha="center",
           va="center", fontsize=7.2, color=GREY)
    b.set_title("Molecular graph")
    pos = {0: (0.6, 1.5), 1: (2.0, 2.2), 2: (2.0, 3.55), 3: (3.4, 1.5)}
    labels = {0: "C", 1: "C", 2: "O", 3: "O"}
    for i, j, order in [(0, 1, 1), (1, 2, 2), (1, 3, 1)]:
        (x0, y0), (x1, y1) = pos[i], pos[j]
        for off in ([0] if order == 1 else [-0.09, 0.09]):
            b.plot([x0 + off, x1 + off], [y0, y1], color=NAVY, lw=1.6, zorder=1)
    for i, (x, y) in pos.items():
        b.scatter([x], [y], s=330, color=PALE if i != 1 else SAND, edgecolor=TEAL if i != 1 else COPPER,
                  linewidth=1.3, zorder=2)
        b.text(x, y, labels[i], ha="center", va="center", fontsize=9, fontweight="bold", zorder=3)
    for i in (0, 2, 3):
        (x0, y0), (x1, y1) = pos[i], pos[1]
        b.annotate("", (x1 + 0.28 * (x0 - x1), y1 + 0.28 * (y0 - y1) - 0.22),
                   (x0 + 0.3 * (x1 - x0), y0 + 0.3 * (y1 - y0) - 0.22),
                   arrowprops=dict(arrowstyle="-|>", color=COPPER, lw=0.9, linestyle="--")) if i != 2 else \
            b.annotate("", (x1 + 0.3, y1 + 0.38), (x0 + 0.3, y0 - 0.38),
                       arrowprops=dict(arrowstyle="-|>", color=COPPER, lw=0.9, linestyle="--"))
    b.text(2, 0.45, "message passing: each atom updates\nits vector from its neighbors", ha="center", va="center",
           fontsize=7.2, color=GREY)
    c.set_title("Fingerprint")
    bits = np.zeros(32, dtype=int)
    bits[[2, 5, 11, 12, 19, 26, 30]] = 1
    for k, bit in enumerate(bits):
        row, col = divmod(k, 8)
        c.add_patch(__import__("matplotlib").patches.Rectangle((0.2 + col * 0.45, 3.3 - row * 0.45), 0.4, 0.4,
                                                             facecolor=TEAL if bit else "white", edgecolor=NAVY,
                                                             linewidth=0.7))
    c.text(2, 0.75, "each bit records whether some\nlocal pattern of atoms occurs;\nthe order of atoms is forgotten",
           ha="center", va="center", fontsize=7.2, color=GREY)
    save(fig, "ch15-representations")


def splits():
    """Figure 15.3: the same model under a random and a scaffold-grouped split."""
    with contextlib.redirect_stdout(io.StringIO()):
        r = runpy.run_path(str(COMPANION / "recipe_split.py"))
    fig, (left, right) = new_figure(2.6, ncols=2)
    names = ["random\nsplit", "scaffold\nsplit"]
    for ax, values, label, top in [(left, [r["random_auc"], r["scaffold_auc"]], "Out-of-fold ROC AUC", 1.0),
                                   (right, [r["random_sim"], r["scaffold_sim"]],
                                    "Mean Tanimoto similarity to\nnearest training molecule", 1.0)]:
        bars = ax.bar(names, values, 0.5, color=[NAVY, "#BFE0DA"], edgecolor=NAVY, linewidth=0.8)
        for i, v in enumerate(values):
            ax.text(i, v + 0.02, f"{v:.2f}", ha="center", fontsize=8)
        ax.set(ylabel=label, ylim=(0, top))
    left.axhline(0.5, color=GREY, lw=0.9, ls="--")
    left.text(0.5, 0.51, "chance", ha="center", va="bottom", fontsize=7, color=GREY)
    left.set_title("Apparent performance")
    right.set_title("Closeness of test to training")
    save(fig, "ch15-splits")


def enrichment():
    """Figure 15.4: an enrichment curve for a synthetic screen of 2,000 compounds, 100 active."""
    rng = np.random.default_rng(154)
    active = np.zeros(2000, dtype=bool)
    active[:100] = True
    score = rng.normal(0, 1, 2000) + 1.6 * active
    order = np.argsort(-score)
    found = np.cumsum(active[order]) / 100
    x = np.arange(1, 2001) / 2000
    fig, ax = new_figure(2.9)
    curves(ax, 100 * x, [(100 * found, "model ranking"), (100 * x, "random order"),
                         (100 * np.minimum(x / 0.05, 1), "perfect ranking")], loc="lower right")
    k = 100                                     # top 5 percent
    ax.plot([5, 5], [0, 100 * found[k - 1]], color=GREY, lw=0.9)
    ax.scatter([5], [100 * found[k - 1]], color=COPPER, zorder=5, s=22)
    ef = found[k - 1] / 0.05
    ax.annotate(f"top 5% of the list holds {100 * found[k - 1]:.0f}% of the actives:\nenrichment factor {ef:.1f}",
                (5, 100 * found[k - 1]), (24, 30), fontsize=7.5, color=INK,
                arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
    ax.set(xlabel="Compounds tested, in ranked order (% of library)", ylabel="Actives found (%)", xlim=(0, 100),
           ylim=(0, 102))
    save(fig, "ch15-enrichment")


if __name__ == "__main__":
    pipeline()
    representations()
    splits()
    enrichment()
