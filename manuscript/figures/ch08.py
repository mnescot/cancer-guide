"""Figures for Chapter 8, Cancer Genomics: Tumor Genomes and Inherited Risk."""
import numpy as np
from matplotlib.patches import Rectangle
from style import (COPPER, FAINT, GOLD, GREY, INK, NAVY, PALE, RULE, SAND,
                   TEAL, Diagram, new_figure, save)


def pipeline():
    """Figure 8.1: from specimen to report."""
    d = Diagram(10, 4.4)
    d.band(0.2, 9.8, 2.55, 4.2, label="Laboratory")
    d.band(0.2, 9.8, 0.15, 2.35, fill=SAND, label="Computation and review")
    top = [("Specimens:\ntumor, normal", 1.25), ("DNA or RNA\nextraction", 3.3),
           ("Library and\ntarget capture", 5.35), ("Sequencer", 7.25),
           ("FASTQ\nreads", 8.9)]
    boxes = [d.box(x, 3.25, t, w=1.75 if i < 3 else 1.35, h=0.85,
                   fill="white") for i, (t, x) in enumerate(top)]
    for a, b in zip(boxes, boxes[1:]):
        d.arrow(a, b)
    low = [("Alignment to\na reference\n(BAM/CRAM)", 8.75),
           ("Variant\ncalling\n(VCF)", 6.85), ("Annotation\nand filtering\n(MAF)", 4.95),
           ("Interpretation\ntiers and\nclasses", 3.0), ("Report", 1.2)]
    lows = [d.box(x, 1.3, t, w=1.6 if i < 4 else 1.2, h=1.05, fill="white",
                  edge=COPPER) for i, (t, x) in enumerate(low)]
    d.arrow(boxes[-1], lows[0])
    for a, b in zip(lows, lows[1:]):
        d.arrow(a, b)
    d.note(5.0, 0.43, "every step can lose information: tumor content, coverage,"
           " reference version, filters, knowledge date", size=6.8, italic=True)
    d.save("ch08-pipeline")


def pileup():
    """Figure 8.2: reads stacked over a reference, depth and allele fraction."""
    fig, ax = new_figure(2.9, grid=False)
    ax.set(xlim=(-7.5, 41), ylim=(-2.2, 12.3))
    ax.axis("off")
    ref = "ACGTTAGCCATGGACTTGACCTAGGATCCAGTTACGGATC"
    site = 19
    for i, base in enumerate(ref):
        ax.text(i + 0.5, 11.2, base, ha="center", va="center", fontsize=7,
                family="DejaVu Sans Mono", color=NAVY,
                fontweight="bold" if i == site else "normal")
    ax.text(-0.6, 11.2, "reference", ha="right", va="center", fontsize=7.5, color=GREY)
    rng = np.random.default_rng(3)
    starts = [0, 3, 6, 8, 10, 11, 13, 15, 16, 18, 2, 12]
    alt_rows = {3, 5, 8}                      # reads that carry the variant
    row = 0
    for k, s in enumerate(starts):
        length = int(rng.integers(13, 18))
        e = min(s + length, len(ref))
        y = 9.8 - row * 0.82
        covers = s <= site < e
        ax.add_patch(Rectangle((s, y - 0.28), e - s, 0.56, facecolor=PALE,
                               edgecolor=RULE, linewidth=0.6))
        if covers:
            alt = k in alt_rows
            ax.text(site + 0.5, y, "T" if alt else "C", ha="center", va="center",
                    fontsize=7, family="DejaVu Sans Mono", fontweight="bold",
                    color="white" if alt else NAVY,
                    bbox=dict(boxstyle="square,pad=0.15", facecolor=COPPER if alt else "none",
                              edgecolor="none"))
        row += 1
    ax.add_patch(Rectangle((site, 0.3), 1, 11.5, facecolor=SAND, edgecolor="none", zorder=0))
    ax.text(-0.6, 5.3, "aligned\nreads", ha="right", va="center", fontsize=7.5, color=GREY)
    ax.annotate("10 reads cover this position (depth 10)\n3 carry T in place of C"
                "\nallele fraction 3/10 = 0.30", (site + 1.1, 0.78), (24.5, -1.0),
                fontsize=7.5, color=INK, va="center",
                arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=0.9))
    ax.text(site + 0.5, -1.4, "variant site", ha="center", fontsize=7.5, color=COPPER)
    save(fig, "ch08-pileup")


def vaf_curves():
    """Figure 8.3: expected allele fraction against purity for several scenarios."""
    p = np.linspace(0.05, 1, 200)
    fig, ax = new_figure(3.0)
    lines = [
        (p * 1 / 2, "somatic, clonal, 1 of 2 copies", TEAL, "-"),
        (p * 0.5 / 2, "somatic, in half the tumor cells", COPPER, "--"),
        (p * 2 / 2, "somatic, clonal, both copies (LOH)", NAVY, ":"),
        (np.full_like(p, 0.5), "inherited, heterozygous", GOLD, "-."),
        ((2 * p + (1 - p)) / 2, "inherited, other allele lost in tumor", GREY, (0, (5, 1))),
    ]
    for y, label, color, style in lines:
        ax.plot(p, y, color=color, linestyle=style, label=label)
    ax.axhline(0.30, color=FAINT, lw=5, zorder=0)
    ax.plot([0.6, 0.3], [0.30, 0.30], "o", color=INK, ms=4, zorder=5)
    ax.annotate("an observed 0.30 sits on\ntwo somatic lines", (0.6, 0.30), (0.63, 0.055),
                fontsize=7.5, color=INK, arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
    ax.set(xlabel="Tumor purity (fraction of cells that are tumor)",
           ylabel="Expected variant allele fraction", xlim=(0, 1.0), ylim=(0, 1.02))
    ax.legend(loc="upper left", fontsize=7.2, ncols=1, bbox_to_anchor=(1.0, 1.0))
    save(fig, "ch08-vaf-purity")


def assays():
    """Figure 8.4: breadth against depth for the main assay types."""
    fig, ax = new_figure(2.9)
    data = [("Targeted panel", 1.5e6, 700, TEAL, "o"), ("Exome", 4e7, 150, COPPER, "s"),
            ("Genome", 3.1e9, 60, NAVY, "^"), ("Plasma ctDNA panel", 3e5, 8000, GOLD, "D")]
    for name, bases, depth, color, marker in data:
        ax.plot(bases, depth, marker, color=color, ms=9, markeredgecolor=INK)
        ax.annotate(name, (bases, depth), textcoords="offset points",
                    xytext=(9, -3), fontsize=8, color=INK)
    ax.set(xscale="log", yscale="log", xlim=(1e5, 4e10), ylim=(15, 40000),
           xlabel="Bases of the genome interrogated (breadth, log scale)",
           ylabel="Typical depth (reads per base, log scale)")
    ax.annotate("", (1.5e5, 4500), (1.5e5, 300),
                arrowprops=dict(arrowstyle="-|>", color=GREY, lw=0.8))
    ax.text(2e5, 1900, "deeper: low allele fractions\nbecome detectable", fontsize=7.3,
            color=GREY, ha="left", va="center")
    ax.annotate("broader: more genes,\nnon-coding and\nstructural events", (2e8, 22), (5e8, 400),
                fontsize=7.3, color=GREY, ha="left")
    ax.text(0.99, 0.02, "orders of magnitude only; real assays vary", transform=ax.transAxes,
            ha="right", fontsize=7, color=GREY, style="italic")
    save(fig, "ch08-assays")


def callable_mask():
    """Figure 8.5: tested-negative, positive, not tested and not evaluable are different states."""
    fig, ax = new_figure(2.9, grid=False)
    rng = np.random.default_rng(5)
    rows, cols = 8, 12
    state = (rng.random((rows, cols)) < 0.14).astype(int)   # 1 = alteration reported
    state[:4, 7:] = 2                                       # old panel: not tested
    state[5, 2:5] = 3                                       # low coverage: not evaluable
    state[2, 0:2] = 3
    state[6, :] = np.where(rng.random(cols) < 0.5, 3, state[6, :])
    fills = {0: "white", 1: COPPER, 2: "#9FB0BC", 3: SAND}

    def cell(x, y, s):
        ax.add_patch(Rectangle((x, y), 0.92, 0.88, facecolor=fills[s], edgecolor=GREY,
                               linewidth=0.6))
        if s == 2:                                   # a slash marks "not tested"
            ax.plot([x + 0.12, x + 0.8], [y + 0.12, y + 0.76], color="white", lw=1.0)
        if s == 3:                                   # a question mark: no usable answer
            ax.text(x + 0.46, y + 0.42, "?", ha="center", va="center", fontsize=6.5,
                    color=COPPER, fontweight="bold")

    for r in range(rows):
        for c in range(cols):
            cell(c, rows - 1 - r, state[r, c])
    ax.set(xlim=(-3.2, cols + 5.6), ylim=(-1.9, rows + 0.9))
    ax.axis("off")
    ax.text(3.4, rows + 0.35, "genes on both panels", ha="center", fontsize=7.5, color=GREY)
    ax.text(9.5, rows + 0.35, "genes added in panel v2", ha="center", fontsize=7.5, color=GREY)
    ax.text(-0.3, rows - 2, "specimens,\npanel v1", ha="right", va="center", fontsize=7.5, color=GREY)
    ax.text(-0.3, 2, "specimens,\npanel v2", ha="right", va="center", fontsize=7.5, color=GREY)
    legend = [(1, "alteration reported"), (0, "tested, none found\n(a measured negative)"),
              (2, "not tested\n(outside the assay)"), (3, "not evaluable\n(too few usable reads)")]
    for i, (s, text) in enumerate(legend):
        y = rows - 1.2 - i * 1.9
        cell(cols + 0.6, y, s)
        ax.text(cols + 1.8, y + 0.44, text, va="center", fontsize=7.3, color=INK)
    ax.text(cols / 2, -1.2, "A matrix that codes the three non-positive states as 0 "
            "records the panel version, not the biology.", ha="center", fontsize=7.5,
            color=GREY, style="italic")
    save(fig, "ch08-callable-mask")


def signatures():
    """Figure 8.6: a mutation catalog as a mixture of signatures."""
    classes = ["C>A", "C>G", "C>T", "T>A", "T>C", "T>G"]
    sig = np.array([[0.05, 0.60, 0.10], [0.05, 0.10, 0.30], [0.70, 0.10, 0.25],
                    [0.05, 0.10, 0.05], [0.10, 0.05, 0.25], [0.05, 0.05, 0.05]])
    exposure = np.array([0.6, 0.3, 0.1])
    fig, axes = new_figure(2.5, ncols=4, sharey=True)
    colors = [TEAL, "#E3B79F", NAVY]
    titles = ["Signature 1", "Signature 2", "Signature 3"]
    x = np.arange(6)
    for k in range(3):
        axes[k].bar(x, sig[:, k], color=colors[k], edgecolor=INK, linewidth=0.4)
        axes[k].set_title(f"{titles[k]}\nweight {exposure[k]:.1f}", fontsize=8)
    bottom = np.zeros(6)
    for k in range(3):
        part = sig[:, k] * exposure[k]
        axes[3].bar(x, part, bottom=bottom, color=colors[k], edgecolor=INK, linewidth=0.4)
        bottom += part
    axes[3].set_title("Tumor catalog\n(weighted sum)", fontsize=8)
    for ax in axes:
        ax.set_xticks(x)
        ax.set_xticklabels(classes, rotation=90, fontsize=6.5)
    axes[0].set_ylabel("Share of mutations")
    save(fig, "ch08-signatures")


if __name__ == "__main__":
    pipeline()
    pileup()
    vaf_curves()
    assays()
    callable_mask()
    signatures()
