"""Shared look for the book's figures.

Every chapter has a script manuscript/figures/chNN.py that imports this module,
draws with matplotlib and calls save(fig, "chNN-name"). Figures are written as
SVG with text converted to outlines, so they render identically on GitHub and
in the PDF. Regenerate them with:  python tools/figures.py [chapter ...]
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

HERE = Path(__file__).resolve().parent
NAVY, INK, TEAL, COPPER, GREY = "#102A40", "#1B2B38", "#006E6A", "#A8421C", "#56697A"
GOLD, PLUM, SKY = "#B8860B", "#6B3A75", "#2F6F9F"
PALE, SAND, FAINT, RULE, MINT = "#EAF4F2", "#FBF1E6", "#DEE9E9", "#B9CDD1", "#85EDCF"
SERIES = [(TEAL, "-"), (COPPER, "--"), (NAVY, ":"), (GOLD, "-."), (PLUM, (0, (5, 1))), (SKY, (0, (1, 1)))]

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8.5, "axes.titlesize": 9.5, "axes.labelsize": 8.5,
    "axes.edgecolor": INK, "axes.labelcolor": INK, "text.color": INK, "xtick.color": INK, "ytick.color": INK,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 8, "legend.frameon": False,
    "axes.spines.top": False, "axes.spines.right": False, "axes.axisbelow": True,
    "axes.titleweight": "bold", "axes.titlelocation": "left", "lines.linewidth": 1.8,
    "svg.fonttype": "path", "svg.hashsalt": "cancer-guide", "figure.dpi": 100,
})

WIDTH = 5.75   # inches: the width of the text column in the PDF


def new_figure(height=3.1, ncols=1, nrows=1, width=WIDTH, grid=True, **kwargs):
    """Return (fig, axes) sized for the text column. `axes` is one Axes or an array."""
    fig, axes = plt.subplots(nrows, ncols, figsize=(width, height), layout="constrained", **kwargs)
    if grid:
        for ax in (axes.flat if hasattr(axes, "flat") else [axes]):
            ax.grid(axis="y", color=FAINT, linewidth=0.8)
    return fig, axes


def curves(ax, x, lines, loc="best"):
    """Plot [(y, label), ...] with the house line styles, distinguishable in greyscale."""
    for (y, name), (color, style) in zip(lines, SERIES):
        ax.plot(x, y, linestyle=style, color=color, label=name)
    ax.legend(loc=loc)


def save(fig, name):
    """Write manuscript/figures/<name>.svg deterministically and close the figure."""
    assert name.startswith(("ch", "app")), name
    fig.savefig(HERE / f"{name}.svg", format="svg", metadata={"Date": None, "Creator": None})
    plt.close(fig)


class Diagram:
    """Box-and-arrow diagrams (pipelines, architectures, timelines) on a unit grid.

        d = Diagram(width=10, height=4)            # coordinate extents, not inches
        a = d.box(1.5, 3, "EHR events", w=2.2)     # centre x, centre y, label
        b = d.box(5, 3, "Point-in-time\njoin", fill=PALE)
        d.arrow(a, b, "release time")
        d.note(5, 1, "what was visible at 08:00?")
        d.save("ch04-pipeline")
    """

    def __init__(self, width=10, height=4, inches=None):
        inches = inches or (WIDTH, WIDTH * height / width)
        self.fig, self.ax = plt.subplots(figsize=inches)
        self.fig.subplots_adjust(0, 0, 1, 1)
        self.ax.set(xlim=(0, width), ylim=(0, height))
        self.ax.axis("off")

    def box(self, x, y, text, w=2.0, h=0.9, fill="white", edge=NAVY, color=INK, bold=False, size=8, round=0.08):
        patch = FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle=f"round,pad=0,rounding_size={round}",
                               facecolor=fill, edgecolor=edge, linewidth=1.1)
        self.ax.add_patch(patch)
        self.ax.text(x, y, text, ha="center", va="center", fontsize=size, color=color,
                     fontweight="bold" if bold else "normal", linespacing=1.25)
        return (x, y, w, h)

    def arrow(self, a, b, text=None, color=NAVY, style="-|>", curve=0.0, dashed=False, size=7.5, offset=0.14):
        (xa, ya, wa, ha), (xb, yb, wb, hb) = a, b
        if abs(xb - xa) * (ha + hb) >= abs(yb - ya) * (wa + wb):     # mostly horizontal
            s = 1 if xb > xa else -1
            start, end = (xa + s * wa / 2, ya), (xb - s * wb / 2, yb)
        else:
            s = 1 if yb > ya else -1
            start, end = (xa, ya + s * ha / 2), (xb, yb - s * hb / 2)
        self.ax.add_patch(FancyArrowPatch(start, end, arrowstyle=style, mutation_scale=9, color=color, linewidth=1.1,
                                          linestyle="--" if dashed else "-", connectionstyle=f"arc3,rad={curve}",
                                          shrinkA=1.5, shrinkB=1.5))
        if text:
            self.ax.text((start[0] + end[0]) / 2, (start[1] + end[1]) / 2 + offset, text, ha="center", va="bottom",
                         fontsize=size, color=GREY)

    def note(self, x, y, text, color=GREY, size=7.5, ha="center", bold=False, italic=False):
        self.ax.text(x, y, text, ha=ha, va="center", fontsize=size, color=color, linespacing=1.3,
                     fontweight="bold" if bold else "normal", fontstyle="italic" if italic else "normal")

    def band(self, x0, x1, y0, y1, fill=PALE, label=None, size=7.5):
        """A shaded region that groups boxes, with an optional label at its top-left."""
        self.ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle="round,pad=0,rounding_size=0.1",
                                         facecolor=fill, edgecolor="none", zorder=0))
        if label:
            self.ax.text(x0 + 0.15, y1 - 0.12, label, ha="left", va="top", fontsize=size, color=TEAL, fontweight="bold")

    def save(self, name):
        save(self.fig, name)
