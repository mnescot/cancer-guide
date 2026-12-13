"""Figures for Chapter 18, Surgery and Radiation Oncology."""
import numpy as np
from matplotlib.patches import Rectangle
from style import (COPPER, FAINT, GREY, NAVY, PALE, SAND, TEAL, Diagram,
                   new_figure, save)


def workflow():
    """Figure 18.1: the radiotherapy workflow and where models are used."""
    d = Diagram(10, 4.2)
    steps = [("Simulation\nCT", "patient in\ntreatment position"),
             ("Contouring", "targets and\norgans at risk"),
             ("Planning", "beams optimized\nto a prescription"),
             ("Checks", "physics and\nphysician review"),
             ("Delivery", "daily fractions,\nimage guidance")]
    uses = ["synthetic CT\nfrom MRI", "auto-contouring", "dose prediction,\nplan automation",
            "error detection,\nplan QA", "motion tracking,\ntoxicity models"]
    boxes = []
    for i, ((title, text), use) in enumerate(zip(steps, uses)):
        x = 1.05 + i * 1.97
        boxes.append(d.box(x, 3.3, title, w=1.6, h=0.75, fill=PALE, edge=TEAL, bold=True))
        d.note(x, 2.55, text, size=6.8)
        d.box(x, 0.65, use, w=1.75, h=0.7, fill=SAND, edge=COPPER, size=6.8)
    for a, b in zip(boxes, boxes[1:]):
        d.arrow(a, b)
    d.ax.annotate("", (3.02, 1.95), (8.93, 1.95), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.1, ls="--"))
    d.ax.plot([8.93, 8.93], [1.95, 2.2], color=NAVY, lw=1.1, ls="--")
    d.ax.annotate("", (3.02, 2.2), (3.02, 1.93), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.1))
    d.note(5.97, 1.75, "adaptive radiotherapy: new anatomy sends the case back to contouring and planning", size=7,
           italic=True)
    d.note(0.2, 1.22, "Where models are used (every output is a draft for review)", ha="left", color=COPPER, bold=True,
           size=7.5)
    d.save("ch18-workflow")


def dose_field():
    y, x = np.mgrid[0:60, 0:80]
    r = np.hypot(x - 34, y - 30)
    return 60 / (1 + np.exp((r - 15) / 2.6))          # synthetic, in "Gy"


def dvh():
    """Figure 18.2: a synthetic dose map and its dose-volume histograms."""
    dose = dose_field()
    y, x = np.mgrid[0:60, 0:80]
    target = np.hypot(x - 34, y - 30) <= 12
    organ = (x >= 54) & (x < 66) & (y >= 18) & (y < 42)
    moved = (x >= 51) & (x < 63) & (y >= 18) & (y < 42)
    fig, (left, right) = new_figure(2.75, ncols=2, grid=False)
    image = left.imshow(dose, cmap="Greys", origin="lower", vmin=0, vmax=65)
    left.contour(target, [0.5], colors=[TEAL], linewidths=1.6)
    left.add_patch(Rectangle((54, 18), 12, 24, fill=False, edgecolor=COPPER, linewidth=1.6))
    left.add_patch(Rectangle((51, 18), 12, 24, fill=False, edgecolor=COPPER, linewidth=1.2, linestyle="--"))
    left.text(34, 30, "target", ha="center", va="center", fontsize=7.5, color="white")
    left.text(67.5, 46, "organ\nat risk", ha="center", va="center", fontsize=7.5, color=COPPER)
    left.set(xticks=[], yticks=[], title="Synthetic dose map")
    fig.colorbar(image, ax=left, shrink=0.8, label="Dose (Gy)")
    levels = np.linspace(0, 65, 131)
    for mask, label, color, style in [(target, "target", TEAL, "-"), (organ, "organ at risk", COPPER, "-"),
                                      (moved, "organ, contour 3 cells\ncloser to target", COPPER, "--")]:
        right.plot(levels, [100 * (dose[mask] >= t).mean() for t in levels], color=color, linestyle=style, label=label)
    right.grid(axis="y", color=FAINT, linewidth=0.8)
    right.set(xlabel="Dose (Gy)", ylabel="Volume receiving at least this dose (%)", xlim=(0, 65), ylim=(0, 104),
              title="Cumulative DVH")
    right.legend(loc="center", fontsize=6.8, bbox_to_anchor=(0.42, 0.5))
    save(fig, "ch18-dvh")


def dice_shapes():
    """Figure 18.3: one displacement, two very different Dice scores."""
    fig, (left, right) = new_figure(2.5, ncols=2, grid=False)
    for ax, width, title, score in [(left, 2, "Thin structure: 40 × 2", "Dice = 0.50"),
                                    (right, 40, "Compact structure: 40 × 40", "Dice = 0.975")]:
        ax.add_patch(Rectangle((0, 0), width, 40, facecolor=PALE, edgecolor=TEAL, linewidth=1.4))
        ax.add_patch(Rectangle((1, 0), width, 40, fill=False, edgecolor=COPPER, linewidth=1.4, linestyle="--"))
        ax.set(xlim=(-12 if width == 2 else -4, 16 if width == 2 else 46), ylim=(-9, 44), aspect="equal",
               xticks=[], yticks=[], title=title)
        for side in ("left", "bottom"):
            ax.spines[side].set_visible(False)
        ax.text((width + 1) / 2, -5, f"shift = 1 unit      {score}", ha="center", fontsize=8, color=NAVY)
    left.text(-10.5, 20, "reference", color=TEAL, fontsize=7.5, rotation=90, va="center")
    left.text(6, 20, "shifted copy", color=COPPER, fontsize=7.5, rotation=90, va="center")
    save(fig, "ch18-dice")


def transform_chain():
    """Figure 18.4: walking a target voxel back to the source grid."""
    d = Diagram(10, 2.5)
    a = d.box(1.15, 1.6, "Target\nvoxel index", w=1.7, h=0.8, fill=PALE, edge=TEAL, bold=True)
    b = d.box(3.85, 1.6, "Target frame\n(mm)", w=1.7, h=0.8)
    c = d.box(6.55, 1.6, "Source frame\n(mm)", w=1.7, h=0.8)
    e = d.box(9.0, 1.6, "Source\nvoxel index", w=1.6, h=0.8, fill=SAND, edge=COPPER, bold=True)
    d.arrow(a, b, "B")
    d.arrow(b, c, "$T^{-1}$")
    d.arrow(c, e, "$A^{-1}$")
    d.note(2.5, 0.75, "target grid geometry:\nspacing, origin, orientation", size=7)
    d.note(5.2, 0.75, "registration, run\nbackwards", size=7)
    d.note(7.8, 0.75, "source grid geometry,\nrun backwards", size=7)
    d.note(5.0, 0.18, "source index  =  inverse(A) · inverse(T) · B · target index      (read right to left)",
           size=7.5, color=NAVY, bold=True)
    d.save("ch18-transform")


def video():
    """Figure 18.5: interval scoring and the cost of looking ahead."""
    fig, (left, right) = new_figure(2.6, ncols=2, grid=False)
    rows = [("true phase", 100, 160, TEAL, None), ("prediction 1", 120, 180, COPPER, "///"),
            ("prediction 2", 80, 140, COPPER, "\\\\\\")]
    for i, (label, a, b, color, hatch) in enumerate(rows):
        left.barh(2 - i, b - a, left=a, height=0.5, color=color if hatch is None else SAND, edgecolor=color,
                  linewidth=1.2, linestyle="-" if hatch != "///" else "--")
        left.text(72, 2 - i, label, ha="right", va="center", fontsize=7.5)
    left.axvline(100, color=NAVY, linestyle=":", linewidth=1)
    left.text(150, 1.45, "20 s late", fontsize=7, color=GREY, ha="center")
    left.text(160, 0.0, "20 s early", fontsize=7, color=GREY, ha="center")
    left.set(xlim=(30, 190), ylim=(-0.6, 2.7), yticks=[], xticks=[80, 100, 120, 140, 160, 180],
             xlabel="Time (s)", title="Same overlap (IoU 0.50)")
    left.spines["left"].set_visible(False)
    rng = np.random.default_rng(18)
    truth = np.zeros(3600, dtype=bool)
    truth[1000:1180] = True
    score = np.clip(0.2 + 0.6 * truth + rng.normal(0, 0.25, 3600), 0, 1)
    padded = np.concatenate([np.full(30, score[0]), score])
    trailing = np.convolve(padded, np.ones(31) / 31, mode="valid")
    centered = np.roll(trailing, -15)
    t = np.arange(960, 1060)
    right.plot(t, score[t], color=FAINT, linewidth=0.8, label="raw score")
    right.plot(t, centered[t], color=TEAL, linestyle="-", label="centered (uses future)")
    right.plot(t, trailing[t], color=COPPER, linestyle="--", label="trailing (causal)")
    right.axvline(1000, color=NAVY, linestyle=":", linewidth=1)
    right.axhline(0.5, color=GREY, linewidth=0.7)
    right.grid(axis="y", color=FAINT, linewidth=0.8)
    right.set(xlabel="Time (s)", ylabel="Phase score", ylim=(0, 1.25), title="Smoothing and delay")
    right.legend(loc="upper left", fontsize=6.8, ncols=1)
    save(fig, "ch18-video")


if __name__ == "__main__":
    workflow()
    dvh()
    dice_shapes()
    transform_chain()
    video()
