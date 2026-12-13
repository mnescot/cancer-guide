"""Figures for Chapter 12, Computational Pathology and Whole-Slide Images."""
import numpy as np
from matplotlib.patches import Rectangle
from style import (COPPER, FAINT, GREY, INK, NAVY, PALE, SAND, TEAL, Diagram,
                   curves, new_figure, save)


def pipeline():
    """Figure 12.1: from tissue to a slide-level prediction."""
    d = Diagram(10, 4.5)
    d.band(0.2, 9.8, 2.55, 4.3, fill="#F4F7F8", label="Laboratory and scanner")
    d.band(0.2, 9.8, 0.2, 2.35, fill="#F4F7F8", label="Computation")
    top = [("Biopsy or\nresection", 1.2), ("Fix, embed,\ncut 4-5 µm\nsections", 3.1), ("Stain\n(H&E, IHC)", 5.0),
           ("Scan at\n20x or 40x", 6.9), ("Whole-slide\nimage\n(pyramid)", 8.8)]
    tb = [d.box(x, 3.3, t, w=1.55, h=1.0, fill="white", size=7.4) for t, x in top]
    for a, b in zip(tb, tb[1:]):
        d.arrow(a, b)
    bottom = [("Slide-level\nprediction", 1.2), ("Aggregator\n(pooling over\nthe bag)", 3.1),
              ("Bag of tile\nembeddings", 5.0), ("Tile encoder\n(often frozen)", 6.9),
              ("Tissue mask\nand tiling", 8.8)]
    bb = [d.box(x, 1.15, t, w=1.55, h=1.0, fill=PALE if i else SAND, edge=TEAL if i else COPPER, size=7.4)
          for i, (t, x) in enumerate(bottom)]
    for a, b in zip(bb[::-1], bb[::-1][1:]):
        d.arrow(a, b)
    d.arrow(tb[-1], bb[-1])
    d.note(5.0, 0.38, "tile coordinates are kept so that weights can be drawn back on the slide", italic=True)
    d.save("ch12-pipeline")


def pyramid():
    """Figure 12.2: pyramid levels and the level-0 reference frame."""
    fig, ax = new_figure(3.3, grid=False)
    ax.set(xlim=(0, 100), ylim=(0, 58))
    ax.set_aspect("equal")
    ax.axis("off")
    # level 0 (left), level 1, level 2 (right); widths in drawing units
    specs = [(2, 7, 48, "Level 0: downsample 1\n0.25 µm per pixel (40x)\n80,000 x 60,000 pixels"),
             (56, 19, 24, "Level 1: downsample 2\n0.5 µm per pixel"),
             (86, 25, 12, "Level 2: downsample 4\n1.0 µm per pixel")]
    for x0, y0, w, text in specs:
        h = w * 0.75
        ax.add_patch(Rectangle((x0, y0), w, h, facecolor=PALE, edgecolor=NAVY, lw=1.1))
        ax.text(x0 + w / 2, y0 + h + 1.5, text, ha="center", va="bottom", fontsize=7.2, color=INK)
        # the same field: top-left at fraction (0.3, 0.2) from the top-left, size 0.26 of the width
        fx, fy, fs = 0.30, 0.20, 0.26
        ax.add_patch(Rectangle((x0 + fx * w, y0 + h - fy * h - fs * w), fs * w, fs * w, facecolor=SAND,
                               edgecolor=COPPER, lw=1.2))
    ax.annotate("field stored as\n(300, 200) in\nlevel-2 pixels;\n256 x 256 there", (90, 30.5), (88, 12), fontsize=7.2,
                color=COPPER, ha="center", va="center", arrowprops=dict(arrowstyle="-", color=COPPER, lw=0.8))
    ax.annotate("the same field starts at\n(1200, 800) in level-0 pixels\nand spans 1024 x 1024 there",
                (20, 26), (30, 13.5), fontsize=7.2, color=COPPER, ha="center", va="center",
                arrowprops=dict(arrowstyle="-", color=COPPER, lw=0.8))
    ax.text(50, 1.5, "read_region(location, level, size): location is always in level-0 pixels; size is in pixels "
            "of the requested level", ha="center", fontsize=7.2, color=GREY, style="italic")
    save(fig, "ch12-pyramid")


def sampling():
    """Figure 12.3: chance that uniform sampling misses every annotated tile."""
    fig, ax = new_figure(2.9)
    x = np.arange(1, 1801)
    curves(ax, x, [(100 * np.cumprod(1 - k / (10001 - x)), f"{k} positive tiles") for k in (5, 20, 50)],
           loc="upper right")
    ax.scatter([256], [59.5], color=NAVY, s=22, zorder=5)
    ax.annotate("256 draws, 20 positive tiles:\nmissed about 6 times in 10", (256, 59.5), (700, 36), fontsize=7.5,
                color=NAVY, arrowprops=dict(arrowstyle="-", color=NAVY, lw=0.8))
    ax.set(xlabel="Tiles sampled without replacement from 10,000 eligible tiles",
           ylabel="Chance of missing every positive tile (%)", xlim=(0, 1800), ylim=(0, 101))
    save(fig, "ch12-sampling")


def attention():
    """Figure 12.4: attention pooling over a bag of tile embeddings."""
    d = Diagram(10, 4.4)
    ys = [3.55, 2.55, 1.0]
    names = ["tile 1", "tile 2", "tile n"]
    hs, ss, ws = [], [], []
    for y, name, i in zip(ys, names, ["1", "2", "n"]):
        hs.append(d.box(1.0, y, f"{name}\nembedding $h_{i}$", w=1.6, h=0.72, fill="white", size=7.4))
        ss.append(d.box(3.35, y, f"score\n$s_{i} = w^T\\tanh(Vh_{i})$", w=2.2, h=0.72, fill=PALE, edge=TEAL,
                        size=7.4))
        d.arrow(hs[-1], ss[-1])
    d.note(1.0, 1.78, "...", size=12)
    d.note(3.35, 1.78, "...", size=12)
    soft = d.box(5.6, 2.3, "softmax\nover the bag\n\nweights $a_i$\nsum to 1", w=1.45, h=3.2, fill=SAND, edge=COPPER,
                 size=7.4)
    for s in ss:
        d.arrow(s, (5.6, s[1], 1.45, 0.72))
    pooled = d.box(7.45, 2.3, "weighted sum\n$z = \\sum_i a_i h_i$", w=1.55, h=0.9, fill=PALE, edge=TEAL, size=7.4)
    head = d.box(9.2, 2.3, "classifier\n$\\hat{p}$", w=1.1, h=0.9, fill="white", size=7.4)
    d.arrow(soft, pooled)
    d.arrow(pooled, head)
    d.note(8.2, 0.75, "one score network (V, w) is shared by\nevery tile of every slide; the slide\nlabel is the only supervision",
           italic=True, size=7.2)
    d.note(8.2, 3.6, "the embeddings $h_i$ are also\nthe terms of the weighted sum", size=7.2)
    d.save("ch12-attention")


if __name__ == "__main__":
    pipeline()
    pyramid()
    sampling()
    attention()
