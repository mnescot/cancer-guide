"""Figures for Chapter 25, Google Cloud for Cohort Analytics."""
import numpy as np
from style import (COPPER, FAINT, GREY, INK, NAVY, PALE, SAND, TEAL, Diagram,
                   new_figure, save)


def architecture():
    """Figure 25.1: the cohort path on Google Cloud."""
    d = Diagram(10, 5.3)
    d.band(0.2, 9.8, 0.25, 5.15, fill="#F4F7F8", label="One region, inside a VPC Service Controls perimeter")
    hc = d.box(1.3, 3.9, "Cloud Healthcare\nAPI: FHIR and\nDICOM stores", w=1.8, h=1.05)
    bq = d.box(4.35, 3.9, "BigQuery:\npartitioned events,\ncohort snapshot", w=2.2, h=1.05, fill=PALE)
    gcs = d.box(7.6, 3.9, "Cloud Storage:\nexported shards\n(object generations)", w=2.3, h=1.05, fill="white")
    vx = d.box(7.6, 1.75, "Vertex AI pipeline:\nprepare, score,\nevaluate", w=2.3, h=1.05, fill=PALE)
    reg = d.box(4.35, 1.75, "Model Registry\nand batch\nprediction", w=2.0, h=1.05)
    out = d.box(1.3, 1.75, "Release table\n+ manifest", w=1.8, h=1.05, fill=SAND, edge=COPPER)
    d.arrow(hc, bq, "export")
    d.arrow(bq, gcs, "extract")
    d.arrow(gcs, vx)
    d.arrow(vx, reg)
    d.arrow(reg, out)
    d.note(4.35, 2.95, "dry run, byte cap,\nparameters", size=7)
    d.note(5, 0.65, "Each job runs as its own service account. Recorded with every release: query text and\n"
                    "parameters, table snapshot time, object generations, pipeline and model identifiers.",
           italic=True)
    d.save("ch25-architecture")


def pruning():
    """Figure 25.2: partition pruning and the byte cap."""
    fig, (left, right) = new_figure(2.7, ncols=2)
    days = np.arange(1, 11)
    chosen = (days >= 2) & (days < 5)
    left.bar(days[~chosen], 4, color=FAINT, edgecolor=GREY, linewidth=0.6, label="not read")
    left.bar(days[chosen], 4, color=TEAL, edgecolor=NAVY, linewidth=1.2, label="read")
    left.set(xticks=days, xlabel="Daily partition (January 2025)", ylabel="Partition size (GiB)", ylim=(0, 6.2),
             title="Window [2 Jan, 5 Jan)")
    left.legend(loc="upper right", ncols=2)
    width = np.arange(1, 11)
    right.step(width, 4 * width, where="mid", color=TEAL, label="with date filter")
    right.plot(width, 4 * width, "o", color=TEAL, ms=3)
    right.axhline(40, color=NAVY, linestyle=":", label="no usable filter")
    right.axhline(12, color=COPPER, linestyle="--", label="cap: 12 GiB")
    right.set(xlabel="Days in the window", ylabel="Data scanned (GiB)", ylim=(0, 62), xticks=[1, 3, 5, 7, 10],
              title="Scan against the cap")
    right.legend(loc="upper left")
    save(fig, "ch25-pruning")


def clocks():
    """Figure 25.3: a report released on Monday and ingested on Thursday."""
    fig, ax = new_figure(2.5, grid=False)
    ax.set(xlim=(-1.3, 5.6), ylim=(-1.5, 2.6))
    ax.axis("off")
    ax.annotate("", (5.4, 0), (-0.4, 0), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.2))
    for i, day in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri"]):
        ax.plot([i, i], [-0.12, 0.12], color=NAVY, lw=1.1)
        ax.text(i, -0.3, day, ha="center", va="top", fontsize=8, color=GREY)
    ax.plot([0, 3], [0, 0], color=COPPER, lw=5, solid_capstyle="butt", alpha=0.85)
    ax.text(1.5, 0.2, "true, released, not yet in the warehouse", ha="center", va="bottom", fontsize=7.5,
            color=COPPER)
    ax.annotate("clinical release time\n(report is valid from here)", (0, 0.14), (0, 1.5), ha="center", fontsize=7.5,
                color=NAVY, arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1))
    ax.annotate("ingestion time\n(warehouse first sees it)", (3, 0.14), (3, 1.5), ha="center", fontsize=7.5,
                color=NAVY, arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1))
    ax.text(1, -0.95, "replay of Tuesday's run:\nmust NOT include it", ha="center", va="center", fontsize=7.5,
            color=INK, bbox=dict(facecolor=SAND, edgecolor=COPPER, boxstyle="round,pad=0.3", lw=0.8))
    ax.text(3.2, -0.95, "Thursday increment:\nselect by ingestion time", ha="center", va="center",
            fontsize=7.5, color=INK, bbox=dict(facecolor=PALE, edgecolor=TEAL, boxstyle="round,pad=0.3", lw=0.8))
    ax.text(4.95, -0.95, "later corrected\ndataset: may\ninclude it as\nof Monday", ha="center", va="center",
            fontsize=7.5, color=GREY)
    save(fig, "ch25-clocks")


def fan_out():
    """Figure 25.4: joining two child tables multiplies rows."""
    d = Diagram(10, 3.9)
    ep = d.box(1.2, 2.2, "1 episode", w=1.6, h=0.7, fill=PALE)
    lab = d.box(3.7, 3.1, "4 laboratory rows", w=2.2, h=0.7)
    med = d.box(3.7, 1.3, "3 medication rows", w=2.2, h=0.7)
    bad = d.box(7.6, 3.1, "join both to the episode:\n4 x 3 = 12 rows\neach lab 3 times, each drug 4 times", w=4.0,
                h=1.0, fill=SAND, edge=COPPER)
    good = d.box(7.6, 1.3, "aggregate each first:\n1 lab summary, 1 medication summary\nthen join: 1 row", w=4.0,
                 h=1.0, fill=PALE, edge=TEAL)
    d.arrow(ep, lab)
    d.arrow(ep, med)
    d.arrow(lab, bad)
    d.arrow(med, good)
    d.arrow(med, bad, dashed=True)
    d.arrow(lab, good, dashed=True)
    d.note(5, 0.35, "For 12,000 episodes the naive join has 12,000 x 4 x 3 = 144,000 rows. Grouping restores 12,000 keys\n"
                    "but sums and counts stay inflated; an average can still look right.", italic=True)
    d.save("ch25-fan-out")


if __name__ == "__main__":
    architecture()
    pruning()
    clocks()
    fan_out()
