"""Figures for Chapter 11, Radiology and Medical Imaging AI."""
import numpy as np
from matplotlib.patches import Rectangle
from style import (COPPER, FAINT, GREY, INK, NAVY, PALE, SAND, TEAL, Diagram,
                   curves, new_figure, save)


def hierarchy():
    """Figure 11.1: the DICOM information hierarchy and the geometry attributes."""
    d = Diagram(10, 4.25)
    levels = [("Patient", "one person\nPatient ID"),
              ("Study", "one visit to the scanner\nStudy Instance UID"),
              ("Series", "one acquisition or\nreconstruction\nSeries Instance UID"),
              ("Instance", "one stored object,\noften one slice\nSOP Instance UID")]
    boxes = []
    for i, (title, text) in enumerate(levels):
        x = 1.3 + i * 2.47
        boxes.append(d.box(x, 3.45, title, w=1.9, h=0.7, fill=PALE, edge=TEAL, bold=True))
        d.note(x, 2.55, text, size=7.2)
    for a, b in zip(boxes, boxes[1:]):
        d.arrow(a, b)
    d.note(5, 4.0, "each level contains one or many objects of the next level", italic=True)
    d.band(0.3, 9.7, 0.2, 1.85, fill="#F4F7F8", label="Attributes of each image instance that a pipeline must read")
    items = [("Pixel Data", "stored integers"),
             ("Rescale Slope,\nRescale Intercept", "integers to\nHounsfield units"),
             ("Pixel Spacing", "mm between rows,\nthen between columns"),
             ("Image Orientation\n(Patient)", "direction of a row,\nthen of a column"),
             ("Image Position\n(Patient)", "center of the\nfirst voxel, mm")]
    for i, (name, meaning) in enumerate(items):
        x = 1.2 + i * 1.9
        d.note(x, 1.15, name, color=NAVY, bold=True, size=7.2)
        d.note(x, 0.58, meaning, size=7)
    d.save("ch11-hierarchy")


def geometry():
    """Figure 11.2: voxel indices and patient coordinates in the worked example."""
    fig, ax = new_figure(3.6, grid=False)
    cols, rows = np.meshgrid(np.arange(0, 8), np.arange(0, 13))
    x = 10 - 0.6 * rows
    y = 20 + 0.8 * cols
    ax.scatter(x, y, s=7, color=GREY, zorder=2, label="voxel centers (slice 2, z = 36 mm)")
    ax.scatter([10], [20], s=55, marker="s", color=NAVY, zorder=3)
    ax.scatter([4], [24], s=70, marker="*", color=COPPER, zorder=4)
    ax.annotate("index (0, 0)\nat (10, 20) mm", (10, 20), (11.6, 20.6), fontsize=7.5, color=NAVY,
                arrowprops=dict(arrowstyle="-", color=NAVY, lw=0.8), va="center")
    ax.annotate("column 5, row 10\nat (4, 24) mm", (4, 24), (0.2, 24.9), fontsize=7.5, color=COPPER,
                arrowprops=dict(arrowstyle="-", color=COPPER, lw=0.8), va="center")
    ax.annotate("", (10, 23.2), (10, 20), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=1.6))
    ax.text(10.25, 22.4, "column index +1:\n(0, +0.8, 0) mm", fontsize=7.5, color=TEAL, va="center")
    ax.annotate("", (6.4, 20), (10, 20), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=1.6))
    ax.text(8.2, 19.35, "row index +1: (-0.6, 0, 0) mm", fontsize=7.5, color=TEAL, ha="center")
    ax.plot([10, 4, 4], [24, 24, 20], color=COPPER, lw=0.8, ls=":")
    ax.set(xlim=(-0.5, 15.5), ylim=(18.8, 26.6), xlabel="Patient x (mm), increasing toward the patient's left",
           ylabel="Patient y (mm), toward the back")
    ax.set_aspect("equal")
    ax.legend(loc="upper right")
    save(fig, "ch11-geometry")


def unet():
    """Figure 11.3: an encoder-decoder segmentation network with skip connections."""
    d = Diagram(10, 4.6)
    enc = [(1.1, 3.6, "full resolution\n32 feature maps"), (2.0, 2.5, "1/2 resolution\n64 maps"),
           (2.9, 1.4, "1/4 resolution\n128 maps")]
    dec = [(7.1, 1.4, "1/4 resolution\n128 maps"), (8.0, 2.5, "1/2 resolution\n64 maps"),
           (8.9, 3.6, "full resolution\n32 maps")]
    bottom = d.box(5.0, 0.45, "bottleneck: 1/8 resolution, 256 maps", w=3.2, h=0.55, fill=SAND, edge=COPPER,
                   size=7.2)
    eb = [d.box(x, y, t, w=1.7, h=0.75, fill=PALE, edge=TEAL, size=7.2) for x, y, t in enc]
    db = [d.box(x, y, t, w=1.7, h=0.75, fill=PALE, edge=TEAL, size=7.2) for x, y, t in dec]
    for a, b in zip(eb, eb[1:]):
        d.arrow(a, b)
    d.arrow(eb[-1], bottom)
    d.arrow(bottom, db[0])
    for a, b in zip(db, db[1:]):
        d.arrow(a, b)
    for i, (a, b) in enumerate(zip(eb, db[::-1])):
        d.arrow(a, b, "skip connection: copy the encoder's maps across and concatenate" if i == 0 else None,
                dashed=True, color=COPPER, offset=0.06, size=7)
    d.note(1.1, 4.3, "image patch in", bold=True, color=NAVY)
    d.note(8.9, 4.3, "label map out", bold=True, color=NAVY)
    d.note(5.0, 2.72, "skip", size=7, color=GREY)
    d.note(5.0, 1.62, "skip", size=7, color=GREY)
    d.note(1.15, 0.8, "encoder: convolve,\nthen downsample\n(what is present?)", size=7.2, color=TEAL)
    d.note(8.85, 0.8, "decoder: upsample,\nthen convolve\n(exactly where?)", size=7.2, color=TEAL)
    d.save("ch11-unet")


def lesions():
    """Figure 11.4: pooled Dice against lesion sensitivity for two models."""
    fig, axes = new_figure(2.55, ncols=3, grid=False)
    panels = [("Reference", (30, 10), "two lesions:\n900 and 100 pixels"),
              ("Model A", (30, 0), "Dice 0.947\nlesions found 1 of 2"),
              ("Model B", (700 / 30, 10), "Dice 0.889\nlesions found 2 of 2")]
    for ax, (title, heights, text) in zip(axes, panels):
        ax.set_aspect("equal")
        ax.set(xlim=(0, 50), ylim=(-13, 54))
        ax.set_title(title)
        for (x, y, w, h), filled in zip([(10, 3, 30, 30), (20, 39, 10, 10)], heights):
            if filled:
                ax.add_patch(Rectangle((x, y), w, filled, facecolor=TEAL, alpha=0.75, edgecolor="none"))
            ax.add_patch(Rectangle((x, y), w, h, edgecolor=INK, facecolor="none", lw=1.3, ls="--"))
        ax.text(25, -7, text, ha="center", va="center", fontsize=7.8, color=NAVY)
        ax.axis("off")
    save(fig, "ch11-lesions")


def dice_size():
    """Figure 11.5: the same boundary error costs small lesions far more Dice."""
    fig, ax = new_figure(2.8)
    diameter = np.linspace(4, 60, 300)
    r = diameter / 2

    def score(err):
        inner = np.clip(r - err, 0, None) ** 3
        return 2 * inner / (r ** 3 + inner)
    curves(ax, diameter, [(score(0.5), "boundary error 0.5 mm"), (score(1.0), "boundary error 1 mm"),
                          (score(2.0), "boundary error 2 mm")], loc="lower right")
    ax.axvline(10, color=GREY, lw=0.8, ls=":")
    ax.text(10.8, 0.08, "10 mm: the RECIST\nmeasurability\nthreshold", fontsize=7.5, color=GREY, va="bottom")
    ax.set(xlabel="Diameter of a spherical lesion (mm)", ylabel="Dice coefficient", xlim=(4, 60), ylim=(0, 1.0))
    save(fig, "ch11-dice-size")


if __name__ == "__main__":
    hierarchy()
    geometry()
    unet()
    lesions()
    dice_size()
