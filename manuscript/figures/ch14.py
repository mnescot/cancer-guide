"""Figures for Chapter 14, Multimodal Foundation Models."""
import contextlib
import io
import runpy
from pathlib import Path

import numpy as np
from matplotlib.patches import Rectangle
from style import (COPPER, FAINT, GREY, INK, NAVY, PALE, SAND, TEAL, Diagram,
                   curves, new_figure, save)

COMPANION = Path(__file__).resolve().parents[2] / "companion" / "ch14"


def dual_encoder():
    """Figure 14.2: two encoders, one shared space, one similarity matrix."""
    d = Diagram(10, 4.2)
    d.band(0.15, 9.85, 2.25, 4.05, fill="#F4F7F8", label="Image branch")
    d.band(0.15, 9.85, 0.15, 1.95, fill=SAND)
    d.note(0.3, 1.78, "Text branch", color=COPPER, bold=True, ha="left")
    i0 = d.box(1.2, 3.05, "Image\n(tile, slide\nor scan)", w=1.6, h=1.0)
    i1 = d.box(3.2, 3.05, "Image\nencoder", w=1.5, h=1.0, fill=PALE, edge=TEAL)
    i2 = d.box(5.15, 3.05, "Project and\nscale to\nunit length", w=1.6, h=1.0, fill=PALE, edge=TEAL)
    t0 = d.box(1.2, 1.0, "Text\n(caption or\nreport section)", w=1.6, h=1.0)
    t1 = d.box(3.2, 1.0, "Text\nencoder", w=1.5, h=1.0, edge=COPPER)
    t2 = d.box(5.15, 1.0, "Project and\nscale to\nunit length", w=1.6, h=1.0, edge=COPPER)
    for a, b in [(i0, i1), (i1, i2), (t0, t1), (t1, t2)]:
        d.arrow(a, b)
    # the batch similarity matrix
    x0, y0, cell = 7.3, 1.25, 0.55
    for r in range(3):
        for c in range(3):
            match = r == c
            d.box(x0 + c * cell, y0 + (2 - r) * cell + 0.25, "match" if match else "", w=cell, h=cell,
                  fill=TEAL if match else "white", color="white", size=5.8, round=0.02)
    d.note(x0 + cell, y0 + 3 * cell + 0.22, "reports 1, 2, 3", size=7)
    d.ax.text(x0 - 0.42, y0 + cell + 0.25, "images 1, 2, 3", fontsize=7, color=GREY, rotation=90, ha="center",
              va="center")
    d.note(x0 + cell, 0.75, "cosine similarity of\nevery image with\nevery report in the batch", size=7)
    d.arrow(i2, (x0 - 0.75, 2.6, 0.1, 0.1))
    d.arrow(t2, (x0 - 0.75, 1.55, 0.1, 0.1))
    d.save("ch14-dual-encoder")


def similarity():
    """Figure 14.3: the lab's similarity matrix and its row-wise probabilities."""
    image = np.array([[1., 0.], [.8, .6], [0., 1.]])
    text = np.array([[.8, .6], [1., 0.], [0., 1.]])
    sim = image @ text.T
    z = sim / 0.1
    prob = np.exp(z - z.max(axis=1, keepdims=True))
    prob /= prob.sum(axis=1, keepdims=True)
    fig, axes = new_figure(2.55, ncols=2, grid=False)
    for ax, m, title, fmt in [(axes[0], sim, "Cosine similarity", "{:.1f}"),
                              (axes[1], prob, "Row softmax, T = 0.1", "{:.3f}")]:
        ax.imshow(m, cmap="Greens", vmin=0, vmax=1.35)
        for r in range(3):
            for c in range(3):
                ax.text(c, r, fmt.format(m[r, c]), ha="center", va="center", fontsize=8.5,
                        fontweight="bold" if r == c else "normal", color=INK)
            ax.add_patch(Rectangle((r - 0.5, r - 0.5), 1, 1, fill=False, edgecolor=COPPER, linewidth=1.6))
        ax.set(xticks=range(3), yticks=range(3), xticklabels=[f"report {i}" for i in range(3)],
               yticklabels=[f"image {i}" for i in range(3)], title=title)
        ax.tick_params(length=0)
        for s in ax.spines.values():
            s.set_visible(False)
    save(fig, "ch14-similarity")


def temperature():
    """Figure 14.4: what temperature changes when two reports compete."""
    x = np.linspace(-.4, .4, 181)
    fig, ax = new_figure(2.8)
    curves(ax, x, [(1 / (1 + np.exp(-x / t)), f"T = {t}") for t in (.1, .05, .3)], "upper left")
    ax.axvline(0, color=GREY, lw=0.7)
    ax.plot([0.2, -0.2], [1 / (1 + np.exp(-2)), 1 / (1 + np.exp(2))], "o", color=NAVY, ms=5)
    ax.annotate("0.881", (0.2, 0.881), (0.29, 0.83), fontsize=7.5, color=GREY,
                arrowprops=dict(arrowstyle="-", color=GREY, lw=0.7))
    ax.annotate("0.119", (-0.2, 0.119), (-0.32, 0.14), fontsize=7.5, color=GREY,
                arrowprops=dict(arrowstyle="-", color=GREY, lw=0.7))
    ax.set(xlabel="Matched similarity minus competing similarity", ylabel="Probability assigned to the match",
           xlim=(-.4, .4), ylim=(0, 1))
    save(fig, "ch14-temperature")


def pools():
    """Figure 14.5: the same models on an easy and a hard candidate pool."""
    with contextlib.redirect_stdout(io.StringIO()):
        results = runpy.run_path(str(COMPANION / "recipe_pools.py"))["results"]
    names = ["Site signature\nonly", "A: signature\n+ content", "B: content\nonly"]
    wide = np.array([v[0] for v in results.values()])
    narrow = np.array([v[1] for v in results.values()])
    fig, (left, right) = new_figure(2.7, ncols=2)
    x = np.arange(3)
    for ax, values, chance, title in [(left, wide, 1 / 400, "All 400 reports as candidates"),
                                      (right, narrow, 1 / 100, "Same-hospital reports only (100)")]:
        ax.bar(x, values, 0.55, color=[FAINT, "#7FBFB4", TEAL], edgecolor=NAVY, linewidth=0.8)
        for i, v in enumerate(values):
            ax.text(i, v + 0.012, f"{v:.2f}\n{v / chance:.0f}× chance", ha="center", fontsize=7.3)
        ax.set(xticks=x, ylim=(0, 0.85), title=title)
        ax.set_xticklabels(names, fontsize=7.3)
    left.set_ylabel("Recall at 1")
    save(fig, "ch14-pools")


def architectures():
    """Figure 14.1: three ways for modalities to meet."""
    d = Diagram(10, 4.4)
    cols = [(1.75, "Contrastive dual encoder", "Output: similarity.\nUse: retrieval,\nzero-shot labels"),
            (5.0, "Generative model", "Output: text.\nUse: drafting, question\nanswering; must be audited"),
            (8.25, "Fusion for prediction", "Output: a risk or class.\nUse: prognosis, response;\nneeds labeled outcomes")]
    for x, title, text in cols:
        d.band(x - 1.5, x + 1.5, 0.1, 4.3, fill="#F4F7F8")
        d.note(x, 4.05, title, bold=True, color=NAVY, size=7.6)
        d.note(x, 0.55, text, size=7)
    # column 1
    a = d.box(1.0, 3.2, "image\nencoder", w=1.2, h=0.7, fill=PALE, edge=TEAL, size=7.3)
    b = d.box(2.5, 3.2, "text\nencoder", w=1.2, h=0.7, edge=COPPER, size=7.3)
    c = d.box(1.75, 1.75, "cosine\nsimilarity", w=1.5, h=0.7, size=7.3)
    d.arrow(a, (1.45, 1.75, 0.1, 0.7))
    d.arrow(b, (2.05, 1.75, 0.1, 0.7))
    # column 2
    a = d.box(4.15, 3.2, "image\nencoder", w=1.15, h=0.7, fill=PALE, edge=TEAL, size=7.3)
    p = d.box(4.15, 2.2, "projector", w=1.15, h=0.5, fill=PALE, edge=TEAL, size=7.3)
    q = d.box(5.75, 2.7, "prompt\ntokens", w=1.1, h=0.7, edge=COPPER, size=7.3)
    m = d.box(5.0, 1.35, "language model", w=2.5, h=0.55, edge=COPPER, size=7.3)
    d.arrow(a, p)
    d.arrow(p, (4.15, 1.35, 0.1, 0.55))
    d.arrow(q, (5.75, 1.35, 0.1, 0.55))
    # column 3
    a = d.box(7.55, 3.2, "image or\ntext\nembedding", w=1.2, h=0.85, fill=PALE, edge=TEAL, size=7)
    b = d.box(8.95, 3.2, "clinical,\ngenomic\ntable", w=1.2, h=0.85, size=7)
    h = d.box(8.25, 1.75, "fusion model\n(early, attention\nor late)", w=1.9, h=0.85, size=7.3)
    d.arrow(a, (7.8, 1.75, 0.1, 0.85))
    d.arrow(b, (8.7, 1.75, 0.1, 0.85))
    d.save("ch14-architectures")


if __name__ == "__main__":
    dual_encoder()
    similarity()
    temperature()
    pools()
    architectures()
