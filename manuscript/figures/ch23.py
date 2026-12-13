"""Figures for Chapter 23, AWS for Reproducible Oncology AI."""
import numpy as np
from matplotlib.patches import Rectangle
from style import (COPPER, FAINT, GREY, INK, NAVY, PALE, SAND, TEAL, Diagram,
                   curves, new_figure, save)


def responsibility():
    """Figure 23.1: who operates which layer under three service models."""
    layers = ["Data, identities,\naccess policy", "Application code\nand model",
              "Runtime, libraries,\noperating system", "Virtual machines,\nnetwork fabric",
              "Buildings, power,\nhardware"]
    models = ["Virtual machine\n(e.g. EC2)", "Managed job\nor container\n(e.g. SageMaker, Batch)",
              "Managed service\n(e.g. S3, DynamoDB)"]
    # 1 = customer, 0 = provider, 0.5 = split
    who = [[1, 1, 1], [1, 1, 0], [1, 0.5, 0], [0, 0, 0], [0, 0, 0]]
    fig, ax = new_figure(3.0, grid=False)
    ax.set(xlim=(-1.25, 3.05), ylim=(-0.8, 6.0))
    ax.axis("off")
    for j, name in enumerate(models):
        ax.text(j + 0.5, 5.5, name, ha="center", va="center", fontsize=7.5, fontweight="bold", color=NAVY,
                linespacing=1.25)
    for i, layer in enumerate(layers):
        y = 4 - i
        ax.text(-0.08, y + 0.5, layer, ha="right", va="center", fontsize=7.5, linespacing=1.25)
        for j in range(3):
            v = who[i][j]
            fill = SAND if v == 1 else PALE if v == 0 else "white"
            ax.add_patch(Rectangle((j + 0.04, y + 0.07), 0.92, 0.86, facecolor=fill,
                                   edgecolor=COPPER if v == 1 else TEAL, linewidth=1.6 if v == 1 else 0.9))
            label = "YOU" if v == 1 else "provider" if v == 0 else "shared"
            ax.text(j + 0.5, y + 0.5, label, ha="center", va="center", fontsize=7.5, color=INK,
                    fontweight="bold" if v == 1 else "normal")
    ax.text(0.9, -0.45, "The top row never moves: the customer always answers\n"
            "for the data and for who may reach it.", ha="center", va="center", fontsize=7.5, color=GREY,
            style="italic")
    save(fig, "ch23-responsibility")


def architecture():
    """Figure 23.2: the overnight workload on AWS."""
    d = Diagram(10, 5.6)
    d.band(0.2, 9.8, 3.55, 5.45, label="Storage (Amazon S3, versioned, encrypted with KMS keys)")
    land = d.box(1.5, 4.3, "Landing bucket\nsource objects", w=2.1, fill="white")
    frozen = d.box(4.2, 4.3, "Frozen input\nprefix + manifest", w=2.2, fill="white")
    attempt = d.box(6.9, 4.3, "Attempt outputs\n(one path each)", w=2.1, fill="white")
    release = d.box(9.0, 4.3, "Release\nmanifest", w=1.3, fill=SAND, edge=COPPER)
    d.band(0.2, 9.8, 1.35, 3.35, fill="#F4F7F8", label="Execution (Step Functions workflow inside a VPC)")
    queue = d.box(1.5, 2.2, "SQS queue\n+ dead-letter\nqueue", w=1.9, h=1.1)
    work = d.box(4.2, 2.2, "Batch Transform\nor AWS Batch workers\n(image from ECR)", w=2.5, h=1.1, fill=PALE)
    valid = d.box(6.9, 2.2, "Validator:\nsets, digests,\ncounts", w=1.9, h=1.1)
    pub = d.box(9.0, 2.2, "Publisher\n(release\nrole)", w=1.3, h=1.1, fill=SAND, edge=COPPER)
    ledger = d.box(3.9, 0.6, "DynamoDB ledger: work identity, lease,\nfencing token, release pointer", w=5.4,
                   h=0.75, fill="white")
    d.box(8.4, 0.6, "CloudTrail:\nwho did what", w=2.2, h=0.75)
    d.arrow(land, frozen)
    d.note(2.85, 4.95, "freeze", size=7)
    d.arrow(land, queue, "event", dashed=True)
    d.arrow(queue, work)
    d.arrow(frozen, work)
    d.arrow(work, attempt)
    d.arrow(attempt, valid)
    d.arrow(valid, pub)
    d.arrow(pub, release)
    d.arrow(work, ledger, dashed=True)
    d.arrow(pub, (6.0, 0.6, 1.2, 0.75), dashed=True)
    d.save("ch23-architecture")


def fencing():
    """Figure 23.3: a stale worker is rejected by its fencing token."""
    fig, ax = new_figure(2.6, grid=False)
    ax.set(xlim=(-2.2, 11.2), ylim=(-0.9, 3.5))
    ax.axis("off")
    rows = {"Worker A": 2.6, "Ledger": 1.4, "Worker B": 0.2}
    for name, y in rows.items():
        ax.plot([0, 10.6], [y, y], color=FAINT, lw=5, solid_capstyle="butt")
        ax.text(-0.25, y, name, ha="right", va="center", fontsize=8, fontweight="bold", color=NAVY)
    ax.plot([0.6, 3.0], [2.6, 2.6], color=TEAL, lw=5, solid_capstyle="butt")
    ax.plot([3.0, 8.4], [2.6, 2.6], color=GREY, lw=5, solid_capstyle="butt", linestyle=(0, (1, 1)))
    ax.plot([5.2, 7.2], [0.2, 0.2], color=COPPER, lw=5, solid_capstyle="butt")
    ax.text(1.8, 3.0, "holds lease, token 5", ha="center", fontsize=7.5, color=TEAL)
    ax.text(5.7, 3.0, "paused (still believes it owns the shard)", ha="center", fontsize=7.5, color=GREY)
    ax.text(6.2, -0.35, "holds lease, token 6", ha="center", fontsize=7.5, color=COPPER)

    def step(x, y0, y1, text, color, ok=True, dx=0.0):
        ax.annotate("", (x, y1), (x, y0), arrowprops=dict(arrowstyle="-|>", color=color, lw=1.1))
        ax.text(x + dx, 1.4, text, ha="center", va="center", fontsize=7, color=INK,
                bbox=dict(facecolor="white" if ok else SAND, edgecolor=color, boxstyle="round,pad=0.25", lw=0.8))

    step(0.6, 2.45, 1.55, "reserve\ntoken 5", TEAL)
    ax.text(4.2, 1.4, "lease\nexpires", ha="center", va="center", fontsize=7, color=INK,
            bbox=dict(facecolor="white", edgecolor=GREY, boxstyle="round,pad=0.25", lw=0.8))
    step(5.2, 0.35, 1.25, "", COPPER)
    ax.text(5.75, 0.82, "takeover:\ntoken 6", ha="center", va="center", fontsize=7, color=COPPER)
    step(7.2, 0.35, 1.25, "commit if\ntoken = 6: OK", COPPER, dx=0.15)
    step(9.3, 2.45, 1.55, "commit if\ntoken = 5:\nREJECTED", NAVY, ok=False)
    ax.annotate("", (10.9, -0.75), (0, -0.75), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1))
    ax.text(10.9, -0.6, "time", ha="right", va="bottom", fontsize=7.5, color=GREY)
    save(fig, "ch23-fencing")


def shards():
    """Figure 23.4: the last shard determines release time."""
    fig, ax = new_figure(2.9)
    x = np.arange(1, 101)
    curves(ax, x, [(q ** x, f"{q * 100:g}% on time per shard") for q in (.999, .99, .98)], "lower left")
    ax.set(xlabel="Number of independent shards that must all finish", ylabel="Probability the release is on time",
           ylim=(0, 1.04), xlim=(1, 100))
    ax.plot([20], [.99 ** 20], "o", color=NAVY, ms=4)
    ax.annotate("20 shards at 99%:\nabout 0.82", (20, .99 ** 20), (33, .93), fontsize=7.5, color=NAVY,
                arrowprops=dict(arrowstyle="-", color=NAVY, lw=0.8))
    ax.plot([100], [.99 ** 100], "s", color=NAVY, ms=4)
    ax.annotate("100 shards at 99%:\nabout 0.37", (100, .99 ** 100), (72, .56), fontsize=7.5, color=NAVY,
                arrowprops=dict(arrowstyle="-", color=NAVY, lw=0.8))
    save(fig, "ch23-shards")


if __name__ == "__main__":
    responsibility()
    architecture()
    fencing()
    shards()
