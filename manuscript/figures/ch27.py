"""Figures for Chapter 27, Monitoring, MLOps and Clinical Governance."""
import numpy as np
from style import (COPPER, FAINT, GREY, INK, NAVY, PALE, SAND, TEAL, Diagram,
                   new_figure, save)


def loop():
    """Figure 27.1: where a deployed model can change, and who watches each point."""
    d = Diagram(10, 4.75)
    d.band(0.2, 9.8, 2.55, 4.55, fill="#F4F7F8", label="The service")
    stages = [("Source\nsystems", 1.2), ("Data\npipeline", 3.1), ("Model\nscores", 5.0), ("Staff\naction", 6.9),
              ("Recorded\noutcome", 8.8)]
    boxes = [d.box(x, 3.3, text, w=1.5, h=0.8, fill="white", bold=True) for text, x in stages]
    for a, b in zip(boxes, boxes[1:]):
        d.arrow(a, b)
    monitors = [("Census and\nschema checks", 1.2, "at arrival"), ("Freshness,\nmissingness, keys", 3.1, "every run"),
                ("Score distribution,\nunscored episodes", 5.0, "every run"), ("Reviews done,\noverrides, delays", 6.9, "each shift"),
                ("Calibration and\ncapture by group", 8.8, "after labels\nmature")]
    for (text, x, when), stage in zip(monitors, boxes):
        m = d.box(x, 1.65, text, w=1.75, h=0.8, fill=PALE, edge=TEAL, size=7)
        d.arrow(stage, m, color=TEAL, dashed=True)
        d.note(x, 0.95, when, size=7, color=TEAL)
    d.ax.annotate("", (6.9, 3.75), (8.8, 3.75), arrowprops=dict(
        arrowstyle="<|-", color=COPPER, lw=1.2, connectionstyle="arc3,rad=0.3"))
    d.note(7.85, 4.25, "action changes the outcome", color=COPPER, size=7, bold=True)
    d.note(5, 0.25, "Monitors are ordered by how soon each can give a reliable answer:\n"
                    "minutes on the left, weeks on the right.", size=7.5, italic=True)
    d.save("ch27-loop")


def maturity():
    """Figure 27.2: when an outcome label becomes usable."""
    fig, ax = new_figure(2.3, grid=False)
    ax.set(xlim=(-1.2, 13.6), ylim=(-1.9, 2.3))
    ax.axis("off")
    ax.annotate("", (13.3, 0), (-0.8, 0), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.2))
    ax.axvspan(0, 7, ymin=0.43, ymax=0.52, color=COPPER, alpha=0.85)
    ax.axvspan(7, 9, ymin=0.43, ymax=0.52, color=TEAL)
    for x in range(0, 13):
        ax.plot([x, x], [-0.12, 0.12], color=NAVY, lw=0.9)
        ax.text(x, -0.3, str(x), ha="center", va="top", fontsize=7.5, color=GREY)
    ax.text(13.3, -0.3, "days since\nindex", ha="center", va="top", fontsize=7, color=GREY)
    ax.text(3.5, 0.35, "outcome window (7 days)", ha="center", va="bottom", fontsize=7.5, color=COPPER)
    ax.text(8.0, 0.35, "reconciliation\nlag (2 days)", ha="center", va="bottom", fontsize=7.5, color=TEAL)
    ax.annotate("score issued:\ninput, score and\nworkload monitors\nstart here", (0, 0.2), (0.2, 1.25), ha="center",
                fontsize=7.5, color=NAVY, arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1))
    ax.annotate("label is mature:\nepisode may enter\noutcome monitors", (9, 0.2), (10.6, 1.35), ha="center",
                fontsize=7.5, color=NAVY, arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1))
    ax.text(4.5, -1.35, "an event recorded on day 3 is known early, but the episode is still immature:\n"
                        "counting it now would favor early positives over patients who are still event-free",
            ha="center", va="center", fontsize=7.5, color=GREY, style="italic")
    save(fig, "ch27-maturity")


def case_mix():
    """Figure 27.3: standardizing a change in the event rate."""
    fig, ax = new_figure(2.7)
    labels = ["Quarter 1\nobserved", "Old rates applied\nto new case mix", "Quarter 2\nobserved",
              "After new outside\nfeed, observed"]
    values = [14, 20, 20, 25]
    colors = [NAVY, PALE, NAVY, COPPER]
    bars = ax.bar(range(4), values, 0.55, color=colors, edgecolor=NAVY, linewidth=0.8)
    for i, v in enumerate(values):
        ax.text(i, v + 0.6, f"{v}%", ha="center", fontsize=8)
    ax.annotate("", (1, 22.8), (0, 22.8), arrowprops=dict(arrowstyle="<|-|>", color=GREY, lw=0.9))
    ax.text(0.5, 23.3, "+6 points: case mix", ha="center", fontsize=7.5, color=GREY)
    ax.annotate("", (3, 28.3), (2, 28.3), arrowprops=dict(arrowstyle="<|-|>", color=COPPER, lw=0.9))
    ax.text(2.5, 28.8, "+5 points: not case mix", ha="center", fontsize=7.5, color=COPPER)
    ax.set(xticks=range(4), xticklabels=labels, ylabel="Seven-day event rate (%)", ylim=(0, 32))
    save(fig, "ch27-case-mix")


def control_chart():
    """Figure 27.4: a weekly count with naive and cluster-adjusted limits."""
    rng = np.random.default_rng(2027)
    p0, clusters, size, icc = 0.20, 40, 5, 0.10
    total = 1 / icc - 1

    def week(p):
        risk = rng.beta(p * total, (1 - p) * total, clusters)
        return rng.binomial(size, risk).sum()
    counts = [week(p0) for _ in range(30)] + [week(0.26) for _ in range(10)]
    n = clusters * size
    sd = np.sqrt(n * p0 * (1 - p0))
    naive, adjusted = n * p0 + 2 * sd, n * p0 + 2 * sd * np.sqrt(1.4)
    fig, ax = new_figure(2.9)
    x = np.arange(1, 41)
    ax.plot(x, counts, "-o", color=NAVY, ms=3, lw=1.1)
    ax.axhline(n * p0, color=GREY, lw=1, label="expected count (40)")
    ax.axhline(naive, color=COPPER, ls="--", lw=1.2, label="limit assuming independence (51.3)")
    ax.axhline(adjusted, color=TEAL, ls="-.", lw=1.2, label="limit with design effect 1.4 (53.4)")
    ax.axvspan(30.5, 40.5, color=SAND, zorder=0)
    ax.text(35.5, 21.5, "true rate 26%", ha="center", fontsize=7.5, color=COPPER)
    ax.text(15, 21.5, "true rate 20% (stable)", ha="center", fontsize=7.5, color=GREY)
    ax.legend(loc="upper left", fontsize=7.5)
    for xi, c in zip(x, counts):
        if c > adjusted:
            ax.plot([xi], [c], "o", ms=7, mfc="none", mec=COPPER, mew=1.3)
    ax.set(xlabel="Week", ylabel="Events among 200 mature episodes", xlim=(0.3, 40.7), ylim=(20, 80))
    save(fig, "ch27-control-chart")


def release():
    """Figure 27.5: staged release with a rollback path."""
    d = Diagram(10, 3.3)
    steps = [("Frozen\nreplay", "same inputs,\nsame outputs?"), ("Shadow\nrun", "live data,\nscores hidden"),
             ("Limited\nrelease", "one team,\nsupervised"), ("Full\nrelease", "monitored,\nowner named")]
    boxes = []
    for i, (title, text) in enumerate(steps):
        x = 1.3 + i * 2.47
        boxes.append(d.box(x, 2.45, title, w=1.9, h=0.8, fill=PALE if i < 2 else SAND,
                           edge=TEAL if i < 2 else COPPER, bold=True))
        d.note(x, 1.65, text, size=7.2)
    for a, b in zip(boxes, boxes[1:]):
        d.arrow(a, b, "gate")
    fallback = d.box(5, 0.55, "Approved fallback: previous version or the manual pathway", w=8.6, h=0.6)
    for b in boxes[2:]:
        d.arrow((b[0] + 0.8, 2.45, 0.01, 0.8), (b[0] + 0.8, 0.55, 0.01, 0.6), color=COPPER, dashed=True)
    d.note(8.15, 1.15, "rollback", color=COPPER, bold=True)
    d.save("ch27-release")


if __name__ == "__main__":
    loop()
    maturity()
    case_mix()
    control_chart()
    release()
