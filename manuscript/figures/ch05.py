"""Figures for Chapter 5, Frameworks, Libraries and Honest Validation."""
import numpy as np
from matplotlib.patches import Rectangle
from style import (COPPER, FAINT, GREY, INK, NAVY, PALE, SAND, TEAL, Diagram,
                   new_figure, save)


def stack():
    """Figure 5.1: the layers of the Python stack used in this book."""
    d = Diagram(10, 4.7)
    layers = [
        (4.15, "Domain libraries", SAND, COPPER,
         ["MONAI\nimaging", "Transformers\ntext, models", "Scanpy, AnnData\nsingle cell", "lifelines,\nscikit-survival"]),
        (3.05, "Modeling\nframeworks", PALE, TEAL,
         ["scikit-learn\ntables, pipelines,\nsplits, metrics", "PyTorch\ntensors, autograd,\ndata loading"]),
        (1.95, "Arrays, tables,\nfile readers", "white", NAVY,
         ["NumPy", "pandas", "PyArrow,\nParquet", "pydicom", "OpenSlide"]),
        (0.85, "Reproducibility", "#F4F7F8", GREY,
         ["pinned environment\n(lock file, container)", "experiment tracking\n(parameters, metrics)", "seeds and\nsplit manifests"]),
    ]
    for y, name, fill, edge, items in layers:
        d.note(0.15, y + 0.17, name, ha="left", bold=True, color=edge, size=7.6)
        width = 7.3 / len(items)
        for i, text in enumerate(items):
            d.box(2.65 + width * (i + 0.5), y - 0.05, text, w=width - 0.14, h=0.86, fill=fill, edge=edge, size=7)
    d.save("ch05-stack")


def splits():
    """Figure 5.2: four ways to divide the same records, and the claim each supports."""
    fig, axes = new_figure(3.5, ncols=4, grid=False)
    rng = np.random.default_rng(2)
    n_people, n_rec = 9, 4
    random_test = rng.random((n_people, n_rec)) < 0.28
    titles = ["Random rows", "Grouped by patient", "Temporal", "Site held out"]
    claims = ["new records of\nknown patients", "new patients,\nsame place and era", "future patients", "a new institution"]
    for k, ax in enumerate(axes):
        ax.set(xlim=(-1.6, n_rec + 0.3), ylim=(-2.4, n_people + 0.4))
        ax.axis("off")
        ax.set_title(titles[k], fontsize=8.5, loc="center")
        for p in range(n_people):
            y = n_people - 1 - p
            for r in range(n_rec):
                if k == 0:
                    kind = "test" if random_test[p, r] else "train"
                elif k == 1:
                    kind = "test" if p >= 7 else "train"
                elif k == 2:
                    # patients ordered by first visit; record r of patient p occurs at time p + 1.5 r
                    first, when = p, p + 1.5 * r
                    kind = "test" if first >= 6 else ("train" if when < 6 else "drop")
                else:
                    kind = "test" if p >= 6 else "train"
                face = {"train": PALE, "test": COPPER, "drop": "white"}[kind]
                edge = {"train": TEAL, "test": NAVY, "drop": FAINT}[kind]
                ax.add_patch(Rectangle((r + 0.08, y + 0.1), 0.8, 0.76, facecolor=face, edgecolor=edge, linewidth=0.8))
                if kind == "test":
                    ax.plot([r + 0.2, r + 0.76], [y + 0.2, y + 0.76], color="white", lw=1)
            ax.text(-0.15, y + 0.48, f"P{p + 1}", ha="right", va="center", fontsize=6.5, color=GREY)
        if k == 3:
            for label, lo, hi in [("site A", 6, 9), ("site B", 3, 6), ("site C", 0, 3)]:
                ax.plot([-1.0, -1.0], [lo + 0.15, hi - 0.15], color=GREY, lw=1)
                ax.text(-1.15, (lo + hi) / 2, label, ha="right", va="center", fontsize=6.5, color=GREY, rotation=90)
        ax.text(n_rec / 2, -0.35, "records per patient  →", ha="center", va="top", fontsize=6.5, color=GREY)
        ax.text(n_rec / 2, -1.25, "claims performance on\n" + claims[k], ha="center", va="top", fontsize=7, color=INK)
    handles = [Rectangle((0, 0), 1, 1, facecolor=PALE, edgecolor=TEAL), Rectangle((0, 0), 1, 1, facecolor=COPPER, edgecolor=NAVY),
               Rectangle((0, 0), 1, 1, facecolor="white", edgecolor=FAINT)]
    fig.legend(handles, ["training", "test", "discarded (after cutoff, known patient)"], loc="outside lower center", ncols=3,
               fontsize=7.5)
    save(fig, "ch05-splits")


def nested():
    """Figure 5.3: nested cross-validation with grouped folds."""
    d = Diagram(10, 4.5)
    d.note(0.2, 4.25, "Outer loop: estimates the performance of the whole procedure", ha="left", bold=True, color=NAVY, size=8)
    for row in range(3):
        y = 3.7 - row * 0.45
        d.note(0.2, y, f"outer fold {row + 1}", ha="left", size=7)
        for j in range(5):
            test = j == row
            d.box(2.2 + j * 1.05, y, "test" if test else "train", w=0.98, h=0.34, fill=COPPER if test else PALE,
                  edge=NAVY if test else TEAL, color="white" if test else INK, size=6.8, round=0.03)
    d.note(8.45, 3.3, "every box is a set\nof whole patients", size=7, italic=True)
    d.band(0.15, 9.85, 0.2, 2.25, fill="#F4F7F8", label="Inner loop, run inside the training part of each outer fold")
    for row in range(3):
        y = 1.55 - row * 0.4
        for j in range(4):
            val = j == row
            d.box(1.0 + j * 0.92, y, "validate" if val else "fit", w=0.86, h=0.3, fill=SAND if val else PALE,
                  edge=COPPER if val else TEAL, size=6.5, round=0.03)
    a = d.box(5.75, 1.15, "choose settings\n(features, penalty)\nby inner score", w=1.7, h=1.0, size=7)
    b = d.box(7.95, 1.15, "refit on all\ntraining patients\nof the outer fold", w=1.7, h=1.0, size=7)
    d.arrow((3.76, 1.15, 0.86, 0.3), a)
    d.arrow(a, b)
    d.arrow(b, (9.5, 2.6, 0.3, 0.3), curve=0.25)
    d.note(9.05, 2.72, "score once on\nthe outer test fold", size=6.8, color=COPPER, bold=True)
    d.save("ch05-nested")


def results():
    """Figure 5.4: what the lab measures."""
    fig, (left, right) = new_figure(2.8, ncols=2, gridspec_kw=dict(width_ratios=[1.35, 1]))
    labels = ["random\nrow folds", "grouped\nfolds", "selection\noutside folds", "selection\ninside folds"]
    values = [1.0, 0.487, 0.925, 0.675]
    colors = [COPPER, TEAL, COPPER, TEAL]
    left.bar(range(4), values, 0.6, color=colors, edgecolor=NAVY, linewidth=0.8)
    for i, v in enumerate(values):
        left.text(i, v + 0.02, f"{v:.3f}", ha="center", fontsize=7.5)
    left.axhline(0.5, color=GREY, lw=0.9, ls="--")
    left.text(1.5, 0.4, "chance", ha="center", fontsize=7, color=GREY, rotation=90)
    left.axvline(1.5, color=FAINT, lw=1)
    left.text(0.5, 1.16, "labels are pure noise\n(accuracy)", ha="center", fontsize=7, color=GREY)
    left.text(2.5, 1.16, "five weak real genes\n(ROC AUC)", ha="center", fontsize=7, color=GREY)
    left.set(xticks=range(4), ylim=(0, 1.32), ylabel="Cross-validated estimate", yticks=np.arange(0, 1.01, 0.25))
    left.set_xticklabels(labels, fontsize=7)
    left.set_title("Leaky and honest estimates")
    rows = [("resample\nrows", 0.72, 0.79, COPPER, "s"), ("resample\npatients", 0.671, 0.828, TEAL, "o")]
    for y, (name, lo, hi, color, marker) in enumerate(rows):
        right.plot([lo, hi], [y, y], color=color, lw=2.2)
        right.plot([0.756], [y], marker=marker, color=color, ms=6)
        right.text((lo + hi) / 2, y + 0.2, f"{lo:.3f} to {hi:.3f}", ha="center", fontsize=7.5)
    right.set(yticks=[0, 1], ylim=(-0.6, 1.7), xlim=(0.62, 0.86), xlabel="ROC AUC, 95% interval")
    right.set_yticklabels([r[0] for r in rows], fontsize=7.5)
    right.grid(axis="y", visible=False)
    right.grid(axis="x", color=FAINT, linewidth=0.8)
    right.set_title("Whose uncertainty?")
    save(fig, "ch05-results")


if __name__ == "__main__":
    stack()
    splits()
    nested()
    results()
