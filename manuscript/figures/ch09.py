"""Figures for Chapter 9, Single-Cell and Spatial Omics."""
import contextlib
import io
import runpy
from pathlib import Path

import numpy as np
from matplotlib.patches import Rectangle
from style import (COPPER, FAINT, GOLD, GREY, INK, NAVY, PALE, RULE, SAND,
                   TEAL, Diagram, curves, new_figure, save)

COMPANION = Path(__file__).resolve().parents[2] / "companion" / "ch09"


def run(name):
    """Execute a companion recipe quietly and return its variables."""
    with contextlib.redirect_stdout(io.StringIO()):
        return runpy.run_path(str(COMPANION / name))


def workflow():
    """Figure 9.1: from tissue to a count matrix to donor-level inference."""
    d = Diagram(10, 5.3)
    d.band(0.2, 9.8, 3.75, 5.15, label="Experiment")
    d.band(0.2, 9.8, 1.95, 3.6, fill=SAND, label="Per-cell analysis")
    d.band(0.2, 9.8, 0.15, 1.8, fill="#EEF1F4", label="Per-donor inference")
    top = [("Tissue from\neach donor", 1.15), ("Dissociate into\nsingle cells", 3.0),
           ("Barcode each\ncell and molecule", 5.0), ("Sequence\nand align", 6.95),
           ("Count matrix\ncells x genes", 8.8)]
    a = [d.box(x, 4.3, t, w=1.5 if i != 2 else 1.8, h=0.8, size=7.6) for i, (t, x) in enumerate(top)]
    mid = [("Quality\ncontrol", 8.8), ("Normalize\nand log", 7.5), ("Variable\ngenes", 6.1),
           ("PCA", 4.9), ("Neighbor\ngraph", 3.7), ("Cluster,\nembed", 2.4), ("Annotate", 1.1)]
    b = [d.box(x, 2.6, t, w=1.15 if t != "PCA" else 0.8, h=0.8, edge=COPPER, size=7.6) for t, x in mid]
    low = [("Sum raw counts per\ndonor and cell type\n(pseudobulk)", 1.6), ("Test each gene\nacross donors", 4.3),
           ("Adjust for\nmultiple testing", 6.6), ("Replicate in\nnew donors", 8.8)]
    c = [d.box(x, 0.85, t, w=2.3 if i == 0 else 1.8, h=0.95, edge=NAVY, size=7.6) for i, (t, x) in enumerate(low)]
    for seq in (a, b, c):
        for u, v in zip(seq, seq[1:]):
            d.arrow(u, v)
    d.arrow(a[-1], b[0])
    d.arrow(b[-1], c[0])
    d.save("ch09-workflow")


def anndata():
    """Figure 9.2: the parts of an AnnData object."""
    fig, ax = new_figure(3.3, grid=False)
    ax.set(xlim=(0, 10), ylim=(0, 5.6))
    ax.axis("off")

    def block(x, y, w, h, fill, title, text, edge=NAVY):
        ax.add_patch(Rectangle((x, y), w, h, facecolor=fill, edgecolor=edge, linewidth=1.0))
        lines = text.count("\n") + 1 if text else 0
        ax.text(x + w / 2, y + h / 2 + 0.12 * lines, title, ha="center", va="center", fontsize=8.5,
                fontweight="bold", color=NAVY, family="DejaVu Sans Mono")
        if text:
            ax.text(x + w / 2, y + h / 2 - 0.16, text, ha="center", va="center", fontsize=7, color=INK,
                    linespacing=1.25)

    ax.add_patch(Rectangle((3.36, 1.34), 3.2, 2.4, facecolor="white", edgecolor=RULE, linewidth=0.9))
    ax.add_patch(Rectangle((3.23, 1.47), 3.2, 2.4, facecolor="white", edgecolor=RULE, linewidth=0.9))
    block(3.1, 1.6, 3.2, 2.4, PALE, "X", "cells x genes matrix\n(often normalized)")
    ax.text(6.62, 1.42, "layers['counts']: raw integer counts", fontsize=7, color=GREY, va="center")
    block(0.3, 1.6, 2.6, 2.4, SAND, "obs", "one row per cell:\ndonor, sample, condition,\nQC metrics, cluster,\ncell type", edge=COPPER)
    block(3.1, 4.2, 3.2, 1.2, SAND, "var", "one row per gene:\nsymbol, highly_variable", edge=COPPER)
    block(6.6, 2.75, 3.1, 1.25, "white", "obsm", "per-cell arrays: X_pca,\nX_umap, spatial")
    block(6.6, 1.75, 3.1, 0.8, "white", "obsp", "cell-cell graphs")
    block(3.1, 0.25, 3.2, 0.85, "white", "uns", "unstructured: parameters, colors")
    ax.text(1.6, 1.3, "n_obs rows", ha="center", fontsize=7, color=GREY)
    ax.text(6.4, 4.8, " n_vars rows", ha="left", fontsize=7, color=GREY)
    save(fig, "ch09-anndata")


def donors():
    """Figure 9.3: where additional cells stop helping."""
    x = np.arange(10, 401)
    fig, ax = new_figure(2.9)
    curves(ax, x, [(np.sqrt(1 / d + 9 / (x * d)), f"{d} donors") for d in (5, 10)]
           + [(np.sqrt(10 / (x * 5)), "5 donors, cells treated as independent")])
    for d in (5, 10):
        ax.axhline(np.sqrt(1 / d), color=GREY, lw=0.7, ls=(0, (1, 3)))
        ax.text(402, np.sqrt(1 / d), f" floor\n $\\sqrt{{1/{d}}}$", fontsize=7, color=GREY, va="center")
    ax.set(xlabel="Cells per donor", ylabel="Standard error of the mean", xlim=(10, 400), ylim=(0, 0.72))
    save(fig, "ch09-donors")


def pseudobulk():
    """Figure 9.4: p-values for genes with no true effect, by unit of analysis."""
    v = run("recipe_pseudobulk.py")
    null = v["null"]
    fig, axes = new_figure(2.6, ncols=2, sharey=True)
    bins = np.linspace(0, 1, 21)
    for ax, p, title, color in [(axes[0], v["p_cell"], "Cells as replicates", COPPER),
                                (axes[1], v["p_bulk"], "Donors as replicates (pseudobulk)", TEAL)]:
        ax.hist(p[null], bins=bins, color=color, edgecolor="white", linewidth=0.5)
        ax.axhline(null.sum() / 20, color=INK, lw=1, ls="--")
        ax.set(title=title, xlabel="p-value for a gene with no true effect", xlim=(0, 1))
    axes[0].set_ylabel("Number of null genes")
    axes[1].text(0.97, null.sum() / 20 + 14, "line: expected count\nif the test is valid", ha="right", fontsize=7.3,
                 color=INK)
    save(fig, "ch09-pseudobulk")


def spatial():
    """Figure 9.5: one section, two permutation nulls."""
    v = run("recipe_spatial.py")
    xy, label, nest, observed = v["xy"], v["label"], v["nest"], v["observed"]
    rng = np.random.default_rng(0)
    fig, (left, right) = new_figure(2.9, ncols=2, grid=False, width_ratios=[1.25, 1])
    left.add_patch(Rectangle((0, 0), 450, 600, facecolor=SAND, edgecolor="none"))
    style = {"stroma": ("o", "#B5C0C8", 5), "tumor": ("s", NAVY, 7), "T": ("^", COPPER, 12)}
    for name, (marker, color, size) in style.items():
        m = label == name
        left.scatter(xy[m, 0], xy[m, 1], s=size, marker=marker, color=color, linewidths=0,
                     label={"T": "T cell", "tumor": "tumor cell", "stroma": "stromal cell"}[name])
    left.set(xlim=(0, 1000), ylim=(0, 600), xticks=[], yticks=[])
    left.set_title("A synthetic tissue section", pad=16)
    left.set_aspect("equal")
    left.text(225, 615, "tumor nest", ha="center", fontsize=7.5, color=GREY)
    left.text(725, 615, "stroma", ha="center", fontsize=7.5, color=GREY)
    left.legend(loc="upper center", bbox_to_anchor=(0.5, -0.02), ncols=3, fontsize=7, handletextpad=0.1,
                columnspacing=0.8)
    for s in left.spines.values():
        s.set_visible(False)

    def sims(groups):
        out = []
        for _ in range(400):
            lab = label.copy()
            for g in np.unique(groups):
                members = np.flatnonzero(groups == g)
                lab[members] = label[rng.permutation(members)]
            out.append(v["unlike_edges"](lab))
        return np.array(out)

    whole, within = sims(np.zeros(len(label), dtype=int)), sims(nest)
    bins = np.linspace(230, 580, 36)
    right.hist(whole, bins=bins, color="#B5C0C8", label="shuffle over\nwhole section")
    right.hist(within, bins=bins, color=TEAL, label="shuffle within\ncompartment")
    right.axvline(observed, color=COPPER, lw=1.6, ls="--")
    right.text(observed + 22, right.get_ylim()[1] * 0.99, "observed", color=COPPER, fontsize=7.5, ha="left",
               va="top", rotation=90)
    right.set(xlabel="T cell to tumor cell edges", ylabel="Permutations", title="Two null distributions")
    right.grid(axis="y", color=FAINT, linewidth=0.8)
    right.legend(loc="upper left", fontsize=7, bbox_to_anchor=(0.3, 0.9))
    save(fig, "ch09-spatial")


if __name__ == "__main__":
    workflow()
    anndata()
    donors()
    pseudobulk()
    spatial()
