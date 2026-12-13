"""Figures for Chapter 10, Multi-Omics Integration."""
import contextlib
import io
import runpy
from pathlib import Path

import numpy as np
from matplotlib.patches import Rectangle
from style import (COPPER, FAINT, GREY, INK, NAVY, PALE, SAND, Diagram,
                   curves, new_figure, save)

COMPANION = Path(__file__).resolve().parents[2] / "companion" / "ch10"


def layers():
    """Figure 10.1: the molecular layers and the assays that read them."""
    d = Diagram(10, 4.5)
    names = [("Genome", "DNA sequence,\ncopy number", "exome or genome\nsequencing"),
             ("Epigenome", "methylation,\nopen chromatin", "methylation arrays,\nATAC-seq"),
             ("Transcriptome", "RNA abundance", "RNA sequencing"),
             ("Proteome", "proteins and their\nmodifications", "mass spectrometry,\nantibody panels"),
             ("Metabolome", "small molecules", "mass spectrometry,\nNMR")]
    d.band(0.15, 9.85, 2.75, 4.3, label="Layer and what varies")
    d.band(0.15, 9.85, 0.95, 2.45, fill=SAND, label="Typical assay")
    boxes = []
    for i, (name, what, assay) in enumerate(names):
        x = 1.1 + i * 1.95
        boxes.append(d.box(x, 3.4, name + "\n" + what, w=1.72, h=1.0, size=7.3))
        d.box(x, 1.55, assay, w=1.78, h=0.8, edge=COPPER, size=6.5)
    for a, b in zip(boxes, boxes[1:]):
        d.arrow(a, b)
    d.note(5.0, 0.6, "information flows mostly left to right, but each step is regulated,", size=7.3, italic=True)
    d.note(5.0, 0.3, "so no layer can be computed from the one before it", size=7.3, italic=True)
    d.save("ch10-layers")


def fusion():
    """Figure 10.2: early, intermediate and late fusion."""
    d = Diagram(10, 4.6)
    for k, (title, x0) in enumerate([("Early fusion", 0.15), ("Intermediate fusion", 3.45), ("Late fusion", 6.75)]):
        d.band(x0, x0 + 3.1, 0.15, 4.45, fill=[PALE, SAND, "#EEF1F4"][k], label=title)
        a = d.box(x0 + 0.85, 3.55, "RNA\nfeatures", w=1.25, h=0.62, size=7.2)
        b = d.box(x0 + 2.25, 3.55, "protein\nfeatures", w=1.25, h=0.62, size=7.2)
        out = d.box(x0 + 1.55, 0.6, "risk", w=0.9, h=0.5, size=7.5, bold=True)
        if k == 0:
            c = d.box(x0 + 1.55, 2.5, "concatenate\n(after scaling)", w=1.9, h=0.62, size=7.2, edge=COPPER)
            m = d.box(x0 + 1.55, 1.5, "one model", w=1.5, h=0.5, size=7.2, edge=COPPER)
            d.arrow(a, c), d.arrow(b, c), d.arrow(c, m), d.arrow(m, out)
        elif k == 1:
            c = d.box(x0 + 1.55, 2.5, "shared latent\nfactors or embedding", w=2.2, h=0.62, size=7.2, edge=COPPER)
            m = d.box(x0 + 1.55, 1.5, "model on factors", w=1.8, h=0.5, size=7.2, edge=COPPER)
            d.arrow(a, c), d.arrow(b, c), d.arrow(c, m), d.arrow(m, out)
        else:
            ma = d.box(x0 + 0.85, 2.5, "RNA\nmodel", w=1.1, h=0.62, size=7.2, edge=COPPER)
            mb = d.box(x0 + 2.25, 2.5, "protein\nmodel", w=1.1, h=0.62, size=7.2, edge=COPPER)
            m = d.box(x0 + 1.55, 1.5, "combine scores", w=1.8, h=0.5, size=7.2, edge=COPPER)
            d.arrow(a, ma), d.arrow(b, mb), d.arrow(ma, m), d.arrow(mb, m), d.arrow(m, out)
    d.save("ch10-fusion")


def batch():
    """Figure 10.3: confounded and balanced designs, and what a classifier recovers."""
    with contextlib.redirect_stdout(io.StringIO()):
        v = runpy.run_path(str(COMPANION / "recipe_batch.py"))
    res = v["results"]
    fig, (left, right) = new_figure(2.7, ncols=2, grid=False, width_ratios=[1, 1.25])
    left.set(xlim=(0, 10), ylim=(0, 6.2))
    left.axis("off")
    for j, (title, cells) in enumerate([("Confounded design", [[200, 0], [0, 200]]),
                                        ("Balanced design", [[100, 100], [100, 100]])]):
        y0 = 3.35 - j * 3.2
        left.text(0.1, y0 + 2.45, title, fontsize=8, fontweight="bold", color=NAVY)
        for c, head in enumerate(["no relapse", "relapse"]):
            left.text(4.4 + c * 2.6, y0 + 1.95, head, ha="center", fontsize=7, color=GREY)
        for r in range(2):
            left.text(2.9, y0 + 1.3 - r * 0.85, f"run {r + 1}", ha="right", va="center", fontsize=7, color=GREY)
            for c in range(2):
                n = cells[r][c]
                left.add_patch(Rectangle((3.2 + c * 2.6, y0 + 0.92 - r * 0.85), 2.4, 0.76,
                                         facecolor=PALE if n else "white", edgecolor=NAVY, linewidth=0.8))
                left.text(4.4 + c * 2.6, y0 + 1.3 - r * 0.85, str(n), ha="center", va="center", fontsize=8)
    right.grid(axis="y", color=FAINT, linewidth=0.8)
    labels = ["confounded,\nno biology", "confounded,\nbiology", "balanced,\nno biology", "balanced,\nbiology"]
    keys = [("confounded", 0.0), ("confounded", 0.6), ("balanced", 0.0), ("balanced", 0.6)]
    x = np.arange(4)
    right.bar(x - 0.19, [res[k][1] for k in keys], 0.36, color=NAVY, label="raw data")
    right.bar(x + 0.19, [res[k][2] for k in keys], 0.36, color="#7FBFB4", edgecolor=NAVY, linewidth=0.6,
              label="after centering by run")
    right.axhline(0.5, color=COPPER, lw=1, ls="--")
    right.text(-0.52, 0.53, "chance", color=COPPER, fontsize=7, ha="left")
    right.set(xticks=x, ylim=(0, 1.3), ylabel="Cross-validated AUC for relapse", yticks=[0, 0.25, 0.5, 0.75, 1.0])
    right.set_xticklabels(labels, fontsize=6.8)
    right.legend(loc="upper right", fontsize=7, ncols=2, columnspacing=1.0)
    save(fig, "ch10-batch")


def factors():
    """Figure 10.4: a two-view factor model."""
    fig, ax = new_figure(2.6, grid=False)
    ax.set(xlim=(0, 10), ylim=(0, 4.4))
    ax.axis("off")

    def mat(x, y, w, h, fill, label, sub=None, edge=NAVY):
        ax.add_patch(Rectangle((x, y), w, h, facecolor=fill, edgecolor=edge, linewidth=1.0))
        ax.text(x + w / 2, y + h / 2, label, ha="center", va="center", fontsize=8.5, color=NAVY, fontweight="bold")
        if sub:
            ax.text(x + w / 2, y - 0.22, sub, ha="center", va="top", fontsize=6.8, color=GREY)

    mat(0.2, 2.5, 2.6, 1.6, PALE, "RNA matrix", None)
    mat(0.2, 0.55, 1.3, 1.6, PALE, "protein\nmatrix", "donors x features")
    ax.text(3.15, 3.3, r"$\approx$", fontsize=13, ha="center", va="center")
    ax.text(3.15, 1.35, r"$\approx$", fontsize=13, ha="center", va="center")
    mat(3.6, 0.55, 0.8, 3.55, SAND, "Z", "donors x factors\n(shared scores)", edge=COPPER)
    ax.text(4.75, 3.3, r"$\times$", fontsize=11, ha="center", va="center")
    ax.text(4.75, 1.35, r"$\times$", fontsize=11, ha="center", va="center")
    mat(5.1, 3.0, 2.6, 0.6, "white", "RNA loadings", None)
    mat(5.1, 1.05, 1.3, 0.6, "white", "protein\nloadings", "factors x features")
    ax.text(8.0, 3.3, "+ noise", fontsize=8, va="center", color=INK)
    ax.text(6.7, 1.35, "+ noise", fontsize=8, va="center", color=INK)
    ax.text(8.0, 1.6, "one row of Z per donor;\na separate loading matrix\nfor each assay", fontsize=7.3, color=GREY,
            va="center", style="italic")
    save(fig, "ch10-factors")


def mixture():
    """Figure 10.5: how shared errors limit what a second model can add."""
    w = np.linspace(0, 1, 200)
    fig, ax = new_figure(2.9)
    curves(ax, w, [(0.04 * w**2 + 0.09 * (1 - w)**2 + 2 * cov * w * (1 - w), f"covariance {cov:+.2f}")
                   for cov in (0.01, 0.04, -0.02)], loc="upper right")
    ax.plot([8 / 11], [0.0318], "o", color=INK, ms=4, zorder=5)
    ax.annotate("minimum 0.0318\nat weight 8/11", (8 / 11, 0.0318), (0.34, 0.012), fontsize=7.5, color=INK,
                arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
    ax.axhline(0.04, color=GREY, lw=0.7, ls=(0, (1, 3)))
    ax.text(0.01, 0.0415, "better model alone", fontsize=7, color=GREY)
    ax.set(xlabel="Weight on the more accurate model", ylabel="Mean squared error of the mixture",
           xlim=(0, 1), ylim=(0, 0.095))
    save(fig, "ch10-mixture")


def service():
    """Figure 10.6: complete-case comparison against service-level comparison."""
    fig, (left, right) = new_figure(2.6, ncols=2, sharey=True)
    for ax, title, base, new in [(left, "400 people with both assays", 0.16, 0.12),
                                 (right, "All 1,000 eligible people", 0.208, 0.192)]:
        ax.bar([0, 1], [base, new], 0.55, color=[NAVY, "#7FBFB4"], edgecolor=NAVY, linewidth=0.6)
        for i, v in enumerate([base, new]):
            ax.text(i, v + 0.004, f"{v:.3f}", ha="center", fontsize=8)
        ax.set(xticks=[0, 1], title=title, xlim=(-0.6, 1.6), ylim=(0, 0.26))
        ax.set_xticklabels(["clinical model\nonly", "two-assay model\nwhere available"], fontsize=7.3)
        ax.text(0.5, 0.238, f"improvement {base - new:.3f}", color=COPPER, fontsize=8, ha="center",
                fontweight="bold")
    left.set_ylabel("Brier score (lower is better)")
    save(fig, "ch10-service")


if __name__ == "__main__":
    layers()
    fusion()
    batch()
    factors()
    mixture()
    service()
