"""Four displays that oncology reviewers expect: a Kaplan-Meier plot with
numbers at risk, a swimmer plot, a waterfall plot and an oncoprint.

All data are synthetic. `survival_plot` returns a Figure; the other three
draw into an Axes that the caller supplies, so they can share one page.
"""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch, Rectangle

BLUE, VERMILLION, GREEN, PURPLE = "#0072B2", "#D55E00", "#009E73", "#CC79A7"
GREY, INK, TILE = "#707070", "#1B1B1B", "#E6E6E6"


def kaplan_meier(time, event):
    """Return step coordinates (t, S) of the Kaplan-Meier estimate."""
    t, s, alive = [0.0], [1.0], 1.0
    for u in np.unique(time[event == 1]):          # each distinct event time
        at_risk = np.sum(time >= u)                # still under observation
        deaths = np.sum((time == u) & (event == 1))
        alive *= 1 - deaths / at_risk
        t.append(float(u))
        s.append(alive)
    return np.array(t), np.array(s)


def survival_plot(arms, ticks, figsize=(5.75, 3.9)):
    """Kaplan-Meier curves with censoring marks and a numbers-at-risk table.

    `arms` maps a label to (time, event, color, linestyle).
    """
    fig, (ax, table) = plt.subplots(
        2, 1, figsize=figsize, sharex=True, layout="constrained",
        gridspec_kw=dict(height_ratios=[4.2, 1]))
    for row, (label, (time, event, color, style)) in enumerate(arms.items()):
        t, s = kaplan_meier(time, event)
        last = time.max()                          # stop where follow-up stops
        ax.step(np.append(t, last), np.append(s, s[-1]), where="post",
                color=color, linestyle=style, label=label)
        censored = time[event == 0]                # a tick for each censoring
        height = s[np.searchsorted(t, censored, side="right") - 1]
        ax.plot(censored, height, "|", color=color, markersize=6)
        for tick in ticks:                         # the table under the axis
            table.text(tick, 1 - row, str(int(np.sum(time >= tick))),
                       ha="center", va="center", fontsize=8, color=color)
        table.text(-0.05, 1 - row, label, transform=table.get_yaxis_transform(),
                   ha="right", va="center", fontsize=8, color=color)
    ax.set(ylabel="Proportion surviving", ylim=(0, 1.02), xlim=(0, max(ticks)))
    ax.legend(frameon=False, loc="upper right")
    ax.spines[["top", "right"]].set_visible(False)
    table.set(ylim=(-0.6, 1.6), xticks=ticks, yticks=[],
              xlabel="Months since randomization")
    table.set_title("Number at risk", fontsize=8, loc="left")
    table.spines[["top", "right", "left"]].set_visible(False)
    return fig


def swimmer_plot(months, response_at, progressed, ax):
    """One bar per patient: time on treatment, with events marked on it."""
    order = np.argsort(months)                     # longest at the top
    for row, i in enumerate(order):
        ax.barh(row, months[i], color=TILE, edgecolor=GREY, height=0.7)
        if not np.isnan(response_at[i]):
            ax.plot(response_at[i], row, "^", color=GREEN, markersize=5)
        if progressed[i]:
            ax.plot(months[i], row, "X", color=VERMILLION, markersize=6)
        else:                                      # still on treatment
            ax.annotate("", (months[i] + 1.1, row), (months[i], row),
                        arrowprops=dict(arrowstyle="-|>", color=INK))
    ax.plot([], [], "^", color=GREEN, label="response first seen")
    ax.plot([], [], "X", color=VERMILLION, label="progression")
    ax.plot([], [], ">", color=INK, label="treatment continuing")
    ax.set(xlabel="Months on treatment", ylabel="Patient", yticks=[],
           title="Swimmer plot")
    ax.legend(frameon=False, fontsize=7, loc="lower right")
    ax.spines[["top", "right"]].set_visible(False)


def waterfall_plot(change, ax):
    """One bar per patient: best percentage change in tumor size, sorted."""
    ordered = np.sort(change)[::-1]                # worst on the left
    shown = np.minimum(ordered, 100)               # clip extreme growth
    kind = np.where(ordered >= 20, 0, np.where(ordered <= -30, 2, 1))
    style = [(VERMILLION, "////", "growth of 20% or more"),
             (TILE, "", "in between"),
             (BLUE, "", "shrinkage of 30% or more")]
    for k, (color, hatch, label) in enumerate(style):
        ax.bar(np.flatnonzero(kind == k), shown[kind == k], width=0.85,
               color=color, hatch=hatch, edgecolor=INK, linewidth=0.4,
               label=label)
    for level in (20, -30):                        # the response thresholds
        ax.axhline(level, color=GREY, linestyle="--", linewidth=1)
    ax.axhline(0, color=INK, linewidth=0.8)
    ax.set(xlabel="Patient (sorted)", ylabel="Best change from baseline (%)",
           xticks=[], ylim=(-105, 105), title="Waterfall plot")
    ax.legend(frameon=False, fontsize=7, loc="upper right")
    ax.spines[["top", "right", "bottom"]].set_visible(False)


# Codes used in the alteration matrix.
NOT_TESTED, NEGATIVE, MISSENSE, TRUNCATING, AMPLIFIED = -1, 0, 1, 2, 3


def oncoprint(matrix, genes, ax):
    """Genes by tumors. 'Not tested' is drawn differently from 'negative'."""
    # Sort tumors: altered in the first gene first, ties broken by the
    # second gene, and so on (np.lexsort treats its LAST key as primary).
    keys = [matrix[g] <= 0 for g in range(len(genes))]
    matrix = matrix[:, np.lexsort(keys[::-1])]
    for g in range(len(genes)):
        for j in range(matrix.shape[1]):
            code = matrix[g, j]
            if code == NOT_TESTED:                 # hollow, hatched tile
                ax.add_patch(Rectangle((j + 0.08, g + 0.1), 0.84, 0.8,
                                       facecolor="white", edgecolor=GREY,
                                       hatch="////", linewidth=0.3))
                continue
            ax.add_patch(Rectangle((j + 0.08, g + 0.1), 0.84, 0.8,
                                   facecolor=VERMILLION if code == AMPLIFIED
                                   else TILE, edgecolor="none"))
            if code in (MISSENSE, TRUNCATING):     # a smaller inset tile
                ax.add_patch(Rectangle((j + 0.08, g + 0.36), 0.84, 0.28,
                                       facecolor=GREEN if code == MISSENSE
                                       else INK, edgecolor="none"))
        tested = np.sum(matrix[g] != NOT_TESTED)   # the honest denominator
        hits = np.sum(matrix[g] > 0)
        ax.text(matrix.shape[1] + 0.4, g + 0.5, f"{hits}/{tested} "
                f"({hits / tested:.0%})", va="center", fontsize=7.5)
    ax.set(xlim=(0, matrix.shape[1] + 5.5), ylim=(len(genes), 0), xticks=[],
           yticks=np.arange(len(genes)) + 0.5)
    ax.set_yticklabels(genes, fontstyle="italic", fontsize=8)
    ax.tick_params(length=0)
    ax.spines[:].set_visible(False)
    ax.set_title("Oncoprint", loc="left")
    ax.text(matrix.shape[1] + 0.4, -0.15, "altered / tested", fontsize=7.5)
    handles = [Patch(facecolor=GREEN, label="missense"),
               Patch(facecolor=INK, label="truncating"),
               Patch(facecolor=VERMILLION, label="amplification"),
               Patch(facecolor=TILE, label="tested, no alteration"),
               Patch(facecolor="white", edgecolor=GREY, hatch="////",
                     label="not tested")]
    ax.legend(handles=handles, loc="upper center", ncols=5, frameon=False,
              bbox_to_anchor=(0.5, 0.02), fontsize=7, handlelength=1.2,
              columnspacing=1)


def simulate_trial(n=60, seed=7):
    """Two arms with exponential survival and staggered administrative
    censoring, as in a trial analyzed before everyone has had an event."""
    rng = np.random.default_rng(seed)
    arms = {}
    for label, median, color, style in [("Standard", 9, VERMILLION, "--"),
                                         ("Experimental", 16, BLUE, "-")]:
        death = rng.exponential(median / np.log(2), n)
        followed = rng.uniform(6, 30, n)           # time until data cut-off
        time = np.minimum(death, followed).round(1)
        arms[label] = (time, (death <= followed).astype(int), color, style)
    return arms


def simulate_responses(n=24, seed=11):
    rng = np.random.default_rng(seed)
    change = np.clip(rng.normal(-18, 42, n), -100, 140).round()
    months = rng.gamma(2.2, 3.2, n).round(1) + 1
    responded = change <= -30
    response_at = np.where(responded, np.minimum(rng.uniform(1.5, 4, n),
                                                 months * 0.8), np.nan)
    progressed = rng.random(n) < np.where(responded, 0.45, 0.85)
    return change, months, response_at, progressed


def simulate_alterations(seed=5, tumors=30):
    rng = np.random.default_rng(seed)
    genes = ["TP53", "KRAS", "PIK3CA", "ERBB2", "BRCA2"]
    rates = [0.50, 0.30, 0.20, 0.15, 0.10]
    matrix = np.zeros((len(genes), tumors), dtype=int)
    for g, rate in enumerate(rates):
        hit = rng.random(tumors) < rate
        kinds = [AMPLIFIED] if genes[g] == "ERBB2" else [MISSENSE, TRUNCATING]
        matrix[g, hit] = rng.choice(kinds, hit.sum())
    # Ten tumors were run on a small panel that did not cover two genes.
    small_panel = rng.permutation(tumors)[:10]
    matrix[np.ix_([3, 4], small_panel)] = NOT_TESTED
    return matrix, genes


if __name__ == "__main__":
    arms = simulate_trial()
    km_figure = survival_plot(arms, ticks=[0, 6, 12, 18, 24, 30])
    for label, (time, event, _, _) in arms.items():
        t, s = kaplan_meier(time, event)
        print(f"{label:12} events {event.sum():2d}, censored "
              f"{(1 - event).sum():2d}, at risk at 12 months "
              f"{np.sum(time >= 12):2d}, S(12) = {s[t <= 12][-1]:.2f}")

    change, months, response_at, progressed = simulate_responses()
    matrix, genes = simulate_alterations()
    cohort_figure = plt.figure(figsize=(5.75, 5.6), layout="constrained")
    grid = cohort_figure.add_gridspec(2, 2, height_ratios=[1.25, 1])
    swimmer_plot(months, response_at, progressed,
                 cohort_figure.add_subplot(grid[0, 0]))
    waterfall_plot(change, cohort_figure.add_subplot(grid[0, 1]))
    oncoprint(matrix, genes, cohort_figure.add_subplot(grid[1, :]))
    print(f"\nshrinkage of 30% or more: {np.sum(change <= -30)} of "
          f"{len(change)} patients")

    for g in (0, 3):
        tested = np.sum(matrix[g] != NOT_TESTED)
        hits = np.sum(matrix[g] > 0)
        print(f"{genes[g]:6} altered in {hits} of {tested} tested "
              f"({hits / tested:.0%}); of all {matrix.shape[1]} tumors "
              f"that would read {hits / matrix.shape[1]:.0%}")
    assert np.sum(matrix[3] == NOT_TESTED) == 10
