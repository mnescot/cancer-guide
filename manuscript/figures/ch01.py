"""Figures for Chapter 1, Cancer for Computational Readers."""
import numpy as np
from style import (COPPER, FAINT, GOLD, GREY, INK, NAVY, PALE, PLUM, SAND, SKY, TEAL,
                   Diagram, new_figure, save)


def progression():
    """Figure 1.1: from one altered cell to metastatic disease."""
    d = Diagram(10, 3.0)
    steps = [("Normal\ntissue", "cells divide only\nwhen signalled", "white"),
             ("Initiated\nclone", "first driver\nmutation", PALE),
             ("Localized\ntumor", "more drivers;\nsubclones diverge", PALE),
             ("Regional\nspread", "invades nearby\ntissue, lymph nodes", SAND),
             ("Metastasis", "colonies in\ndistant organs", SAND)]
    boxes = []
    for i, (title, text, fill) in enumerate(steps):
        x = 1.05 + i * 1.97
        boxes.append(d.box(x, 2.1, title, w=1.6, h=0.85, fill=fill,
                           edge=COPPER if i > 2 else NAVY, bold=True))
        d.note(x, 1.2, text, size=7.2)
    for a, b in zip(boxes, boxes[1:]):
        d.arrow(a, b)
    d.ax.annotate("", (9.6, 0.42), (0.4, 0.42), arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1))
    d.note(5, 0.2, "years to decades of accumulating mutations and selection", italic=True)
    d.note(2.03, 2.78, "screening aims to find disease here", color=TEAL, size=7.2)
    d.ax.plot([1.3, 5.7], [2.64, 2.64], color=TEAL, lw=1.2)
    d.note(7.94, 2.78, "symptoms often begin here", color=COPPER, size=7.2)
    d.ax.plot([6.2, 9.7], [2.64, 2.64], color=COPPER, lw=1.2)
    d.save("ch01-progression")


def continuum():
    """Figure 1.2: the care continuum and the data each phase produces."""
    d = Diagram(10, 4.1)
    phases = [("Prevention\nand risk", "family history\ngermline tests\nexposures"),
              ("Screening", "invitations\nscreen images\nrecalls"),
              ("Diagnosis,\nstaging", "biopsy, imaging\npathology\ngenomics, stage"),
              ("Treatment", "orders, doses\nsurgery notes\nradiation plans\ntoxicities"),
              ("Follow-up,\nsurvivorship", "follow-up scans\ntumor markers\npatient reports"),
              ("Advanced\ndisease", "lines of therapy\npalliative care\ndate of death")]
    boxes = []
    for i, (title, data) in enumerate(phases):
        x = 0.88 + i * 1.648
        boxes.append(d.box(x, 3.1, title, w=1.32, h=0.8, fill=PALE if i < 3 else SAND,
                           edge=TEAL if i < 3 else COPPER, bold=True, size=6.9))
        d.box(x, 1.55, data, w=1.5, h=1.45, fill="white", edge=FAINT, size=6.4, color=GREY)
        d.ax.plot([x, x], [2.7, 2.28], color=FAINT, lw=1)
    for a, b in zip(boxes, boxes[1:]):
        d.arrow(a, b)
    d.ax.annotate("", (boxes[3][0], 3.52), (boxes[4][0], 3.52),
                  arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1, ls="--", connectionstyle="arc3,rad=0.45"))
    d.note((boxes[3][0] + boxes[4][0]) / 2, 3.95, "recurrence", size=6.8)
    d.note(0.15, 0.42, "Data produced", ha="left", bold=True, color=NAVY, size=7.5)
    d.note(1.72, 0.42, "by different departments, in different systems, on different clocks", ha="left",
           italic=True)
    d.save("ch01-continuum")


def journey():
    """Figure 1.3: one patient's course, with lines of therapy and endpoints."""
    fig, ax = new_figure(2.75, grid=False)
    ax.set(xlim=(-1.6, 19.6), ylim=(-2.5, 3.4))
    ax.axis("off")
    ax.annotate("", (19.4, 0), (-1.2, 0), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.1))
    ax.barh(0, 8.3, left=1.0, height=0.5, color=TEAL)
    ax.barh(0, 4.4, left=10.2, height=0.5, color=SKY)
    ax.text(5.15, 0, "line 1", color="white", ha="center", va="center", fontsize=7.5, fontweight="bold")
    ax.text(12.4, 0, "line 2", color="white", ha="center", va="center", fontsize=7.5, fontweight="bold")
    marks = [(0, "diagnosis\n(biopsy)", 1.5), (0.25, "staging\nCT", 2.7), (3.8, "scan:\nresponse", 1.5),
             (9.3, "scan:\nprogression", 1.5), (14.6, "scan:\nprogression", 1.5), (18.4, "death", 1.5)]
    for x, label, y in marks:
        ax.plot([x, x], [0.28, y - 0.25], color=GREY, lw=0.8)
        ax.plot(x, 0.28, "v", color=NAVY, markersize=4)
        ax.text(x, y - 0.2, label, ha="center", va="bottom", fontsize=7, color=INK)
    for y, x0, x1, label, color in [(-0.85, 1.0, 9.3, "progression-free survival, line 1 (8.3 months)", TEAL),
                                    (-1.5, 1.0, 18.4, "overall survival from start of treatment (17.4 months)", COPPER),
                                    (-2.15, 0, 18.4, "overall survival from diagnosis (18.4 months)", NAVY)]:
        ax.annotate("", (x1, y), (x0, y), arrowprops=dict(arrowstyle="|-|", color=color, lw=1.2, mutation_scale=3))
        ax.text((x0 + x1) / 2, y + 0.12, label, ha="center", va="bottom", fontsize=7, color=color)
    ax.text(19.5, -0.42, "months", ha="right", fontsize=7, color=GREY)
    save(fig, "ch01-journey")


def migration():
    """Figure 1.4: stage migration from the chapter lab."""
    fig, (left, right) = new_figure(2.7, ncols=2, width_ratios=[1.15, 1])
    stages = ["localized", "regional", "metastatic", "all stages"]
    old, new = [69.1, 35.0, 11.3, 47.8], [69.1, 39.0, 17.0, 47.8]
    x = np.arange(4)
    left.bar(x - 0.19, old, 0.36, color=NAVY, label="old scanner")
    left.bar(x + 0.19, new, 0.36, color="#7FBFB4", edgecolor=NAVY, linewidth=0.6, label="new scanner")
    for i, (a, b) in enumerate(zip(old, new)):
        left.text(i - 0.19, a + 1.5, f"{a:.0f}", ha="center", fontsize=7)
        left.text(i + 0.19, b + 1.5, f"{b:.0f}", ha="center", fontsize=7)
    left.set(xticks=x, xticklabels=stages, ylim=(0, 85), ylabel="Five-year survival (%)",
             title="Survival by recorded stage")
    left.tick_params(axis="x", labelsize=7)
    left.legend(loc="upper right")
    counts_old, counts_new = [8790, 9394, 1816], [8790, 7245, 3965]
    right.bar(x[:3] - 0.19, counts_old, 0.36, color=NAVY)
    right.bar(x[:3] + 0.19, counts_new, 0.36, color="#7FBFB4", edgecolor=NAVY, linewidth=0.6)
    right.set(xticks=x[:3], xticklabels=stages[:3], ylabel="Patients", title="Who is in each stage")
    right.tick_params(axis="x", labelsize=7)
    right.annotate("2,149 patients\nrelabeled", (2.19, 4150), (1.95, 8300), fontsize=7, color=COPPER, ha="center",
                   arrowprops=dict(arrowstyle="-|>", color=COPPER, lw=1, connectionstyle="arc3,rad=-0.2"))
    save(fig, "ch01-stage-migration")


def task_map():
    """Figure 1.5: data modalities, AI task families and where the book covers them."""
    d = Diagram(10, 4.6)
    d.note(1.45, 4.35, "Data", bold=True, color=NAVY, size=8.5)
    d.note(5.0, 4.35, "What the model does", bold=True, color=NAVY, size=8.5)
    d.note(8.55, 4.35, "Used for", bold=True, color=NAVY, size=8.5)
    data = ["Records and registries (Ch. 4)", "Genomics and omics (Ch. 8-10)", "Radiology images (Ch. 11)",
            "Pathology slides (Ch. 12)", "Clinical text (Ch. 13)", "Patient reports (Ch. 21)"]
    tasks = [("Perceive", "detect, segment, measure", TEAL), ("Predict", "risk, prognosis, response", SKY),
             ("Extract and retrieve", "read, summarize, match", GOLD), ("Generate and design", "molecules, plans, drafts", PLUM),
             ("Estimate effects", "what would change outcomes", COPPER)]
    uses = ["Screening and diagnosis\n(Ch. 6, 11, 12)", "Treatment selection\n(Ch. 17-19)", "Discovery and trials\n(Ch. 15, 16, 20)",
            "Supportive care\n(Ch. 21)", "Operations and safety\n(Ch. 23-27)"]
    for i, t in enumerate(data):
        d.box(1.45, 3.75 - i * 0.66, t, w=2.75, h=0.5, size=6.8, fill="white")
    for i, (t, sub, color) in enumerate(tasks):
        y = 3.72 - i * 0.8
        d.box(5.0, y, "", w=2.6, h=0.62, fill="white", edge=color)
        d.note(5.0, y + 0.12, t, bold=True, color=color, size=7.6)
        d.note(5.0, y - 0.14, sub, size=6.8)
    for i, t in enumerate(uses):
        d.box(8.55, 3.72 - i * 0.8, t, w=2.55, h=0.62, size=6.9, fill=PALE, edge=TEAL)
    for x in (3.2, 6.75):
        d.ax.annotate("", (x + 0.25, 2.1), (x - 0.25, 2.1), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.6))
    d.save("ch01-task-map")


if __name__ == "__main__":
    progression()
    continuum()
    journey()
    migration()
    task_map()
