"""Figures for Chapter 4, Clinical Data: Records, Standards and Time."""
import numpy as np
from style import (COPPER, FAINT, GREY, INK, NAVY, PALE, SAND, TEAL, Diagram,
                   new_figure, save)


def sources():
    """Figure 4.1: where oncology data are produced and how they reach an analyst."""
    d = Diagram(10, 5.0)
    d.band(0.15, 2.95, 0.2, 4.8, fill="#F4F7F8", label="Source systems")
    d.band(3.55, 6.35, 0.2, 4.8, fill="#F4F7F8", label="Integration")
    d.band(6.85, 9.85, 0.2, 4.8, fill="#F4F7F8", label="Consumers")
    names = ["Laboratory system (LIS)", "Pathology and molecular lab", "Radiology (RIS, PACS)",
             "Pharmacy and infusion", "Radiation oncology system"]
    left = [d.box(1.6, 4.05 - i * 0.62, n, w=2.6, h=0.46, size=7.3) for i, n in enumerate(names)]
    d.note(1.6, 0.75, "also: outside hospitals, claims,\npatient-reported data, devices", size=6.8, italic=True)
    engine = d.box(4.95, 3.35, "Interface engine\n(HL7 v2 messages,\nFHIR resources)", w=2.3, h=1.1, fill=PALE, edge=TEAL)
    ehr = d.box(4.95, 1.3, "EHR: encounters,\norders, results,\nnotes, medications", w=2.3, h=1.1, fill=PALE, edge=TEAL,
                bold=True)
    for b in left:
        d.arrow(b, engine)
    d.arrow(engine, ehr)
    portal = d.box(8.37, 4.0, "Clinician view\n(chart, portal: minutes)", w=2.7, h=0.7)
    wh = d.box(8.37, 1.8, "Data warehouse\n(nightly load; OMOP)", w=2.7, h=0.7)
    reg = d.box(8.37, 2.9, "Cancer registry\n(abstracted months later)", w=2.7, h=0.7, fill=SAND, edge=COPPER)
    extract = d.box(8.37, 0.7, "Research extract\n(final state, one date)", w=2.7, h=0.7, fill=SAND, edge=COPPER)
    d.arrow(ehr, portal, curve=-0.25)
    d.arrow(ehr, wh)
    d.arrow(ehr, reg)
    d.arrow(wh, extract)
    d.arrow(reg, wh, dashed=True)
    d.note(4.95, 0.45, "each hop adds delay and may\ndrop earlier record versions", size=6.8, italic=True)
    d.save("ch04-sources")


def visibility():
    """Figure 4.2: the same result, visible to two consumers at different times."""
    fig, ax = new_figure(2.5, grid=False)
    bands = [("Portal", 1, [(5, 10, TEAL, "result visible"), (10, 15.4, FAINT, "withdrawn")]),
             ("Warehouse", 0, [(8, 13, NAVY, "result visible"), (13, 15.4, FAINT, "withdrawn")])]
    for _, row, spans in bands:
        for left, right, color, text in spans:
            ax.barh(row, right - left, left=left, height=0.34, color=color, edgecolor=NAVY, linewidth=0.7)
            ax.text((left + right) / 2, row, text, ha="center", va="center", fontsize=7.5,
                    color=INK if color == FAINT else "white")
    for t in (6, 9, 11, 14):
        ax.axvline(t, color=COPPER, ls=":", lw=1.4, zorder=0)
        ax.text(t, 1.7, f"forecast\nat {t}", ha="center", va="bottom", fontsize=7, color=COPPER,
                bbox=dict(facecolor="white", edgecolor="none", pad=1))
    ax.axvspan(10, 13, ymin=0.05, ymax=0.22, color=SAND, zorder=0)
    ax.text(11.5, -0.5, "stale period: withdrawn at the\nsource, still served downstream", ha="center", va="center",
            fontsize=7, color=COPPER, bbox=dict(facecolor=SAND, edgecolor="none", pad=1.5))
    ax.plot([2], [1], marker="v", color=GREY, ms=6)
    ax.text(2, 1.2, "test\nperformed", ha="center", va="bottom", fontsize=7, color=GREY)
    ax.set(yticks=[0, 1], yticklabels=["Warehouse", "Portal"], xticks=range(1, 16), xlim=(1, 15.4),
           ylim=(-0.85, 2.4), xlabel="Hours from a common origin")
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    save(fig, "ch04-visibility")


def order():
    """Figure 4.3: the three steps of a point-in-time join, and the wrong order."""
    d = Diagram(10, 4.6)
    d.note(0.25, 4.33, "Fact z at prediction time 8.   Revision 1: event hour 1, released hour 2, value 4.0.\n"
           "Revision 2, a correction: event hour 9, released hour 7, value 5.0.", ha="left", size=7.2, color=INK)
    d.band(0.15, 9.85, 2.2, 3.95, fill=PALE, label="Correct order")
    a = d.box(1.75, 2.95, "1  Visibility\nreleased <= 8\n\nkeeps rev 1, rev 2", w=2.4, h=1.15, size=7.5)
    b = d.box(4.75, 2.95, "2  Authority\nlatest revision per fact\n\nkeeps rev 2", w=2.6, h=1.15, size=7.5)
    c = d.box(7.75, 2.95, "3  Eligibility\nevent <= 8, not withdrawn\n\nrev 2 fails: no value", w=2.6, h=1.15, size=7.5)
    d.arrow(a, b)
    d.arrow(b, c)
    d.note(9.45, 2.95, "z is\nabsent", bold=True, color=TEAL, size=7.5)
    d.band(0.15, 9.85, 0.15, 1.95, fill=SAND)
    d.note(0.3, 1.78, "Eligibility before authority (wrong)", ha="left", bold=True, color=COPPER)
    e = d.box(1.75, 0.85, "Visibility\nreleased <= 8\n\nkeeps rev 1, rev 2", w=2.4, h=1.1, size=7.5, edge=COPPER)
    f = d.box(4.75, 0.85, "Eligibility\nevent <= 8\n\ndrops rev 2, keeps rev 1", w=2.6, h=1.1, size=7.5, edge=COPPER)
    g = d.box(7.75, 0.85, "Authority\nlatest of what is left\n\nrev 1 wins", w=2.6, h=1.1, size=7.5, edge=COPPER)
    d.arrow(e, f, color=COPPER)
    d.arrow(f, g, color=COPPER)
    d.note(9.45, 0.85, "z = 4.0\nrevived", bold=True, color=COPPER, size=7.5)
    d.save("ch04-order")


def testing():
    """Figure 4.4: more tests, more apparent positives, with no change in true status."""
    fig, ax = new_figure(2.7)
    n = np.arange(1, 11)
    for rate, (color, style, marker) in zip((0.02, 0.05), ((TEAL, "-", "o"), (COPPER, "--", "s"))):
        ax.plot(n, 1 - (1 - rate) ** n, linestyle=style, marker=marker, ms=4, color=color,
                label=f"false-positive probability {rate:.2f} per test")
    ax.annotate("five tests: 0.096", (5, 1 - 0.98 ** 5), (6.1, 0.035), fontsize=7.5, color=GREY,
                arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
    ax.set(xlabel="Number of independent tests per patient", xticks=n, ylim=(0, 0.45),
           ylabel="Probability of at least one\nfalse-positive result")
    ax.legend(loc="upper left")
    save(fig, "ch04-testing")


def cohort():
    """Figure 4.5: the windows that define a cohort around an index date."""
    fig, ax = new_figure(2.9, grid=False)
    ax.set(xlim=(-215, 300), ylim=(-1.0, 4.9))
    ax.axis("off")
    ax.plot([0, 0], [-0.4, 3.95], color=NAVY, lw=1.3)
    ax.text(0, 4.45, "index date\n(prediction time)", ha="center", va="center", fontsize=7.5, color=NAVY,
            fontweight="bold")
    ax.plot([215, 215], [-0.4, 3.95], color=COPPER, lw=1.1, ls=":")
    ax.text(215, 4.45, "data cut\n(extract date)", ha="center", va="center", fontsize=7.5, color=COPPER)
    # (row, label, record start, index, event day or None)
    rows = [(3, "A  included, event", -110, 0, 120),
            (2, "B  included, no event", -110, 0, None),
            (1, "C  excluded: lookback\n    not covered by record", -30, 0, 60),
            (0, "D  excluded: outcome\n    window passes data cut", 20, 110, None)]
    for y, name, start, index, event in rows:
        ax.plot([start, 215], [y, y], color=GREY, lw=1)
        ax.barh(y, 90, left=index - 90, height=0.32, color=PALE, edgecolor=TEAL, linewidth=0.9)
        ax.barh(y, 180, left=index, height=0.32, color=SAND, edgecolor=COPPER, linewidth=0.9)
        if index:
            ax.plot([index, index], [y - 0.32, y + 0.32], color=NAVY, lw=1.3)
        if start > index - 90:
            ax.barh(y, start - (index - 90), left=index - 90, height=0.32, color="white", edgecolor=TEAL,
                    linewidth=0.9, linestyle="--")
        ax.plot([start], [y], marker="|", color=GREY, ms=9, mew=1.4)
        if event:
            ax.plot([event], [y], marker="D", color=NAVY, ms=5)
        ax.text(-213, y, name, ha="left", va="center", fontsize=7.2, color=INK)
    ax.text(-45, -0.72, "lookback (baseline)\nwindow: features", ha="center", va="center", fontsize=7.2, color=TEAL)
    ax.text(90, -0.72, "outcome window: label\n(diamond marks an event)", ha="center", va="center", fontsize=7.2,
            color=COPPER)
    save(fig, "ch04-cohort")


if __name__ == "__main__":
    sources()
    visibility()
    order()
    testing()
    cohort()
