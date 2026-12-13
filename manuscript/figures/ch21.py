"""Figures for Chapter 21, Survivorship, Supportive Care and Patient-Reported Outcomes."""
import contextlib
import io
import runpy
from pathlib import Path

import numpy as np
from style import (COPPER, FAINT, GOLD, GREY, INK, NAVY, PALE, SAND, TEAL, Diagram,
                   new_figure, save)

COMPANION = Path(__file__).resolve().parents[2] / "companion" / "ch21"


def continuum():
    """Figure 21.1: phases of care after diagnosis and the timescales of late effects."""
    d = Diagram(10, 4.0)
    phases = [("Active treatment", "weeks to months", 1.45), ("Recovery and\ntransition", "first 1 to 2 years", 3.95),
              ("Long-term\nsurvivorship", "years to decades", 6.45), ("Advanced disease,\nend of life", "any time", 8.7)]
    boxes = []
    for (title, when, x) in phases:
        boxes.append(d.box(x, 3.3, title, w=2.1, h=0.8, fill=PALE, edge=TEAL, bold=True, size=7.4))
        d.note(x, 2.72, when, size=7.2, italic=True)
    d.arrow(boxes[0], boxes[1])
    d.arrow(boxes[1], boxes[2])
    d.arrow(boxes[2], boxes[3], dashed=True)
    effects = ["nausea, pain, infection,\nmouth sores, anxiety",
               "fatigue, neuropathy,\nreturn to work, fear\nof recurrence",
               "heart and bone effects,\ncognition, fertility,\nsecond cancers",
               "symptom burden,\ngoals of care,\ncaregiver strain"]
    for (_, _, x), text in zip(phases, effects):
        d.note(x, 2.05, text, size=7.2, color=INK)
    d.band(0.3, 9.7, 0.95, 1.45, fill=SAND)
    d.note(5, 1.2, "Supportive and palliative care: symptom, psychosocial and financial support in every phase",
           color=COPPER, bold=True, size=7)
    d.band(0.3, 9.7, 0.3, 0.8, fill="#F4F7F8")
    d.note(5, 0.55, "Patient-reported outcomes: the direct measurement of how the person feels and functions",
           color=NAVY, bold=True, size=7)
    d.save("ch21-continuum")


def loop():
    """Figure 21.2: a closed review loop, counted from invitation to resolution."""
    d = Diagram(10, 3.9)
    names = [("Eligible", "everyone the\nservice is for"), ("Reached", "invitation\ndelivered"),
             ("Completed", "questionnaire\nreturned"), ("Flagged", "meets an\nalert rule"),
             ("Acknowledged", "seen by a\nnamed person"), ("Acted on", "call, visit or\nreferral"),
             ("Resolved", "confirmed by\nthe patient")]
    xs = [0.8 + i * 1.4 for i in range(7)]
    boxes = []
    for i, ((title, sub), x) in enumerate(zip(names, xs)):
        late = i >= 3
        boxes.append(d.box(x, 2.75, title, w=1.24, h=0.62, fill=SAND if late else PALE,
                           edge=COPPER if late else TEAL, bold=True, size=6.4))
        d.note(x, 2.12, sub, size=6.6)
    for a, b in zip(boxes, boxes[1:]):
        d.arrow(a, b)
    d.note(xs[1], 3.55, "measurement: who is heard?", color=TEAL, bold=True)
    d.note(xs[4] + 0.7, 3.55, "response: what happens next?", color=COPPER, bold=True)
    # The leaks: where people leave the pathway unseen.
    for x, text in [(xs[0] + 0.7, "no device,\nno language\nversion"), (xs[1] + 0.7, "too unwell,\ntoo busy,\nno trust"),
                    (xs[3] + 0.7, "reviewer\nabsent"), (xs[5] + 0.7, "handoff\nlost")]:
        d.ax.annotate("", (x, 1.42), (x, 1.8), arrowprops=dict(arrowstyle="-|>", color=GREY, lw=0.9, linestyle="--"))
        d.note(x, 1.07, text, size=6.6, italic=True)
    d.band(5.2, 9.8, 0.12, 0.52, fill="#F4F7F8")
    d.note(7.5, 0.32, "urgent symptoms bypass the loop entirely", size=6.8, color=NAVY)
    d.band(0.2, 4.8, 0.12, 0.52, fill="#F4F7F8")
    d.note(2.5, 0.32, "phone, paper and interpreter routes join here", size=6.8, color=NAVY)
    d.save("ch21-loop")


def illusion():
    """Figure 21.4: the responder mean improves while the cohort mean worsens."""
    rng = np.random.default_rng(2106)
    n, weeks = 400, np.arange(7)
    worsening = rng.random(n) < 0.45
    start = rng.normal(5.0, 1.0, n)
    slope = np.where(worsening, 0.5, -0.2)
    fatigue = np.clip(start[:, None] + slope[:, None] * weeks + rng.normal(0, 0.6, (n, 7)), 0, 10)
    # The chance of answering falls as current fatigue rises (missing not at random).
    p = 1 / (1 + np.exp(-(6.5 - 1.0 * fatigue)))
    p[:, 0] = 1.0
    seen = rng.random((n, 7)) < p
    cohort = fatigue.mean(axis=0)
    responders = np.array([fatigue[seen[:, t], t].mean() for t in weeks])
    fig, (top, bottom) = new_figure(3.6, nrows=2, sharex=True, gridspec_kw=dict(height_ratios=[3, 1.15]))
    top.plot(weeks, responders, "-o", color=TEAL, markersize=4, label="people who answered (what the dashboard shows)")
    top.plot(weeks, cohort, "--s", color=COPPER, markersize=4, label="everyone enrolled (known only in simulation)")
    top.set(ylabel="Mean fatigue (0 to 10)", ylim=(3.9, 6.4), title="A falling mean among a shrinking group")
    top.legend(loc="upper left")
    counts = seen.sum(axis=0)
    bottom.bar(weeks, counts, 0.6, color=FAINT, edgecolor=NAVY, linewidth=0.7)
    for t, c in zip(weeks, counts):
        bottom.text(t, c + 12, str(c), ha="center", fontsize=7.5)
    bottom.set(xlabel="Week of follow-up", ylabel="Answered", ylim=(0, 520), xticks=weeks, yticks=[0, 200, 400])
    save(fig, "ch21-illusion")


def mechanisms():
    """Figure 21.3: the three missing-data mechanisms as arrows into 'responded'."""
    d = Diagram(10, 3.55)
    panels = [("MCAR", "missing completely\nat random", 1.75), ("MAR", "missing at random,\ngiven what we observed", 5.0),
              ("MNAR", "missing not\nat random", 8.25)]
    for name, sub, x in panels:
        d.band(x - 1.5, x + 1.5, 0.2, 3.4, fill="#F4F7F8")
        d.note(x, 3.13, name, bold=True, color=NAVY, size=9)
        base = d.box(x - 0.75, 2.3, "baseline\nscore", w=1.15, h=0.62, fill=PALE, edge=TEAL, size=7.3)
        out = d.box(x + 0.75, 2.3, "follow-up\nscore", w=1.15, h=0.62, fill=SAND, edge=COPPER, size=7.3)
        resp = d.box(x, 1.05, "answered?", w=1.15, h=0.5, size=7.3)
        d.arrow(base, out)
        if name == "MCAR":
            d.note(x, 1.62, "chance alone", size=7, italic=True)
        if name == "MAR":
            d.ax.annotate("", (x - 0.2, 1.32), (x - 0.75, 1.97), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=1.6))
        if name == "MNAR":
            d.ax.annotate("", (x + 0.2, 1.32), (x + 0.75, 1.97), arrowprops=dict(arrowstyle="-|>", color=COPPER, lw=1.6,
                                                                                 linestyle="--"))
        d.note(x, 0.48, sub, size=7.2)
    d.save("ch21-mechanisms")


def tipping():
    """Figure 21.5: a tipping point by hand, and three estimators under three mechanisms."""
    with contextlib.redirect_stdout(io.StringIO()):
        sim = runpy.run_path(str(COMPANION / "recipe_mechanisms.py"))
    fig, (left, right) = new_figure(2.9, ncols=2, gridspec_kw=dict(width_ratios=[1, 1.12]))
    m = np.linspace(0, 10, 50)
    left.plot(m, 2.8 + 0.3 * m, color=TEAL)
    left.axhline(5, color=COPPER, linestyle="--", linewidth=1.2)
    left.plot([22 / 3], [5], "o", color=NAVY, markersize=5)
    left.annotate("tipping point\nm = 7.33", (22 / 3, 5), (5.3, 5.38), fontsize=7.5, color=NAVY, ha="center",
                  arrowprops=dict(arrowstyle="-", color=NAVY, lw=0.8))
    left.text(0.2, 5.06, "baseline mean 5", fontsize=7.5, color=COPPER)
    left.annotate("if they match\nresponders:\nm = 4, mean 4.0", (4, 4), (6.9, 3.2), fontsize=7.5, color=GREY,
                  ha="center", va="center", arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
    left.plot([4], [4], "s", color=GREY, markersize=4)
    left.set(xlabel="Assumed mean of the 30 non-responders, m", ylabel="Cohort mean at one year",
             xlim=(0, 10), ylim=(2.6, 6.0), title="What must the silent 30 report?")
    names = ["MCAR", "MAR", "MNAR"]
    marks = [("o", TEAL, "complete case"), ("s", GOLD, "weighted (IPW)"), ("^", NAVY, "multiple imputation")]
    right.axvline(sim["truth"], color=COPPER, linestyle="--", linewidth=1.2)
    right.text(sim["truth"] + 0.012, 3.25, "truth", fontsize=7.5, color=COPPER, va="top")
    for row, name in enumerate(names):
        for k, (marker, color, label) in enumerate(marks):
            right.plot(sim["results"][name][k], 2 - row + (1 - k) * 0.2, marker, color=color, markersize=5.5,
                       label=label if row == 0 else None, markeredgecolor=INK, markeredgewidth=0.5)
    right.set(yticks=[2, 1, 0], yticklabels=names, ylim=(-0.5, 3.3), xlim=(3.95, 4.7),
              xlabel="Estimated cohort mean", title="Which estimators recover it?")
    right.grid(axis="y", visible=False)
    right.grid(axis="x", color=FAINT, linewidth=0.8)
    right.legend(loc="upper left", fontsize=7, handletextpad=0.2, borderaxespad=0.1)
    save(fig, "ch21-tipping")


if __name__ == "__main__":
    continuum()
    loop()
    illusion()
    mechanisms()
    tipping()
