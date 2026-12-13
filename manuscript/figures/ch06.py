"""Figures for Chapter 6, Screening and Early Detection at Low Prevalence."""
import numpy as np
from style import (COPPER, FAINT, GREY, INK, NAVY, PALE, SAND, TEAL, Diagram,
                   curves, new_figure, save)


def cascade():
    """Figure 6.1: the screening cascade, with where people leave it."""
    d = Diagram(10, 3.5)
    steps = ["Eligible\npopulation", "Invitation", "Screening\ntest", "Recall for\nassessment",
             "Biopsy or\nreference test", "Diagnosis and\ntreatment"]
    boxes = []
    for i, text in enumerate(steps):
        boxes.append(d.box(0.9 + i * 1.64, 2.55, text, w=1.48, h=0.85, size=6.9,
                           fill=PALE if i < 3 else SAND, edge=TEAL if i < 3 else COPPER, bold=True))
    for a, b in zip(boxes, boxes[1:]):
        d.arrow(a, b)
    losses = ["not on the\nregister", "does not\nattend", "negative screen:\nroutine recall;\ninterval cancers\narise here",
              "does not\nreturn; waits\nfor a slot", "benign result:\nfalse positive", "includes\noverdiagnosed\ncancers"]
    for i, text in enumerate(losses):
        x = 0.9 + i * 1.64
        d.ax.annotate("", (x, 1.5), (x, 2.1), arrowprops=dict(arrowstyle="-|>", color=GREY, lw=0.9, linestyle="--"))
        d.note(x, 0.95, text, size=7)
    d.note(2.54, 3.3, "everyone, almost all without cancer", color=TEAL, bold=True)
    d.note(7.46, 3.3, "a small flagged minority, limited by capacity", color=COPPER, bold=True)
    d.save("ch06-cascade")


def tree():
    """Figure 6.2: natural frequencies for the chapter's running example."""
    d = Diagram(10, 3.9)
    root = d.box(5, 3.4, "10,000 people screened", w=3.0, h=0.6, bold=True)
    sick = d.box(2.5, 2.25, "100 have cancer\n(prevalence 1%)", w=2.6, h=0.75, fill=PALE, edge=TEAL)
    well = d.box(7.5, 2.25, "9,900 do not", w=2.6, h=0.75, fill="#F4F7F8")
    tp = d.box(1.25, 0.9, "90 test positive\n(true positives)", w=2.2, h=0.8, fill=PALE, edge=TEAL, bold=True)
    fn = d.box(3.75, 0.9, "10 test negative\n(missed)", w=2.2, h=0.8)
    fp = d.box(6.25, 0.9, "495 test positive\n(false positives)", w=2.2, h=0.8, fill=SAND, edge=COPPER, bold=True)
    tn = d.box(8.75, 0.9, "9,405 test negative", w=2.2, h=0.8)
    d.arrow(root, sick)
    d.arrow(root, well)
    d.arrow(sick, tp)
    d.arrow(sick, fn)
    d.arrow(well, fp)
    d.arrow(well, tn)
    d.note(1.6, 1.62, "sensitivity 90%", ha="right")
    d.note(6.55, 1.62, "1 - specificity = 5%", ha="right")
    d.note(5, 0.2, "585 referrals, of whom 90 have cancer:  PPV = 90 / 585 = 15%", color=NAVY, bold=True, size=8)
    d.save("ch06-tree")


def ppv():
    """Figure 6.3: positive predictive value against prevalence."""
    fig, ax = new_figure(3.0)
    x = np.linspace(0.001, 0.1, 150)
    curves(ax, 100 * x, [(100 * 0.9 * x / (0.9 * x + (1 - x) * (1 - c)), f"{100 * c:.0f}% specificity")
                         for c in (0.99, 0.98, 0.95)], "lower right")
    ax.axvline(1, color=GREY, lw=0.8, linestyle=":")
    ax.plot([1, 1], [15.4, 47.6], "o", color=INK, ms=3.5)
    ax.annotate("15%", (1, 15.4), (1.35, 9), fontsize=7.5, color=GREY)
    ax.annotate("48%", (1, 47.6), (0.25, 55), fontsize=7.5, color=GREY)
    ax.set(xlabel="Disease prevalence (%)", ylabel="Positive predictive value (%)", xlim=(0, 10), ylim=(0, 100))
    save(fig, "ch06-ppv")


def calibration():
    """Figure 6.4: a miscalibrated score before and after logistic recalibration."""
    from sklearn.linear_model import LogisticRegression
    rng = np.random.default_rng(113)
    x = rng.normal(size=1600)
    y = rng.binomial(1, 1 / (1 + np.exp(1.6 - x)))
    score = (2.2 * x - 0.6).reshape(-1, 1)
    cal = LogisticRegression(C=1000).fit(score[:800], y[:800])
    before = 1 / (1 + np.exp(-score[800:, 0]))
    after = cal.predict_proba(score[800:])[:, 1]
    truth = y[800:]
    fig, (left, right) = new_figure(2.8, ncols=2)
    for ax, p, title in [(left, before, "Before recalibration"), (right, after, "After recalibration")]:
        order = np.argsort(p)
        groups = np.array_split(order, 8)
        ax.plot([0, 1], [0, 1], color=GREY, lw=0.9, linestyle=":")
        ax.plot([p[g].mean() for g in groups], [truth[g].mean() for g in groups], "o-", color=TEAL, ms=4)
        ax.set(xlim=(0, 1), ylim=(0, 1), xlabel="Mean predicted probability", title=title)
        ax.set_aspect("equal")
    left.set_ylabel("Observed fraction with disease")
    left.annotate("predictions too high:\npoints fall below\nthe diagonal", (0.62, 0.36), (0.36, 0.82), fontsize=7.5,
                  color=GREY, ha="center", arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
    save(fig, "ch06-calibration")


def decision_curve():
    """Figure 6.5: net benefit of a risk model, of referring everyone and of referring no one."""
    rng = np.random.default_rng(6)
    people = 20_000
    risk = 1 / (1 + np.exp(-(-4.9 + 1.5 * rng.normal(size=people))))
    cancer = rng.binomial(1, risk)
    ts = np.linspace(0.005, 0.25, 120)
    model, everyone = [], []
    for t in ts:
        flag = risk >= t
        w = t / (1 - t)
        model.append(((flag & (cancer == 1)).sum() - w * (flag & (cancer == 0)).sum()) / people)
        everyone.append((cancer.sum() - w * (cancer == 0).sum()) / people)
    fig, ax = new_figure(3.0)
    curves(ax, 100 * ts, [(model, "Refer by model at this threshold"), (everyone, "Refer everyone"),
                          (np.zeros_like(ts), "Refer no one")], "upper right")
    ax.set(xlabel="Threshold probability (%)", ylabel="Net benefit per person screened", xlim=(0, 25),
           ylim=(-0.006, 0.02))
    ax.annotate("crosses zero at\nthe prevalence (2%)", (2.04, 0), (5.5, -0.0042), fontsize=7.5, color=GREY,
                arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
    save(fig, "ch06-decision-curve")


def biases():
    """Figure 6.6: lead-time bias (top) and length bias (bottom)."""
    fig, (top, bottom) = new_figure(4.3, nrows=2, grid=False)
    # Lead time: one patient, two clocks.
    top.set(xlim=(-0.4, 10.6), ylim=(-0.75, 2.9), xticks=range(0, 9, 2), yticks=[], xlabel="Years since the tumor became detectable",
            title="Lead time: the same death, a longer measured survival")
    top.spines["left"].set_visible(False)
    for y, dx, label, color in [(2.0, 5, "Without screening: symptoms lead to diagnosis in year 5", NAVY),
                                (0.7, 2, "With screening: found in year 2", TEAL)]:
        top.plot([0, 8], [y, y], color=FAINT, lw=5, solid_capstyle="butt")
        top.plot([dx, 8], [y, y], color=color, lw=5, solid_capstyle="butt")
        top.plot(8, y, "x", color=INK, ms=7, mew=1.6)
        top.text(0, y + 0.3, label, fontsize=7.5, color=color)
        top.text((dx + 8) / 2, y - 0.45, f"survival after diagnosis: {8 - dx} years", fontsize=7.5, ha="center",
                 color=GREY)
    top.text(8.3, 1.35, "death in year 8,\neither way", fontsize=7.5, color=INK, va="center")
    top.annotate("", (2, -0.15), (5, -0.15), arrowprops=dict(arrowstyle="<->", color=COPPER, lw=1))
    top.text(3.5, -0.6, "lead time: 3 years", fontsize=7.5, ha="center", color=COPPER)
    # Length bias: fast and slow tumors against one screen.
    bottom.set(xlim=(-0.4, 10.6), ylim=(-0.6, 9.3), xticks=range(0, 9, 2), yticks=[], xlabel="Calendar time (years)",
               title="Length bias: a screen meets slow tumors more often")
    bottom.spines["left"].set_visible(False)
    starts = [0.2, 1.5, 2.9, 4.6, 5.9, 7.2]
    for i, s in enumerate(starts):                      # fast tumors: one year preclinical
        hit = s <= 5 <= s + 1
        bottom.plot([s, s + 1], [8 - i * 0.55] * 2, color=COPPER if hit else "#D9B9A8", lw=3.2,
                    solid_capstyle="butt")
    for i, s in enumerate([-0.3, 1.2, 2.2, 3.4, 4.5, 5.2]):   # slow tumors: four years preclinical
        hit = s <= 5 <= s + 4
        bottom.plot([max(s, -0.4), min(s + 4, 9.0)], [3.6 - i * 0.6] * 2, color=TEAL if hit else "#A9CFCB", lw=3.2,
                    linestyle="-", solid_capstyle="butt")
    bottom.axvline(5, color=INK, lw=1.1, linestyle="--")
    bottom.text(5.1, 8.85, "one screen", fontsize=7.5, color=INK)
    bottom.text(9.2, 6.6, "fast tumors,\ndetectable\nfor 1 year:\n1 of 6 found", fontsize=7.5, color=COPPER, va="center",
                ha="left")
    bottom.text(9.2, 2.1, "slow tumors,\ndetectable\nfor 4 years:\n4 of 6 found", fontsize=7.5, color=TEAL, va="center",
                ha="left")
    save(fig, "ch06-biases")


if __name__ == "__main__":
    cascade()
    tree()
    ppv()
    calibration()
    decision_curve()
    biases()
