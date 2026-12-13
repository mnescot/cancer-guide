"""Figures for Chapter 26, Privacy and Federated Learning."""
import numpy as np
from style import (COPPER, FAINT, GREY, INK, NAVY, PALE, SAND, TEAL, Diagram,
                   curves, new_figure, save)


def linkage():
    """Figure 26.1: a linkage attack joins two tables on quasi-identifiers."""
    d = Diagram(10, 4.2)
    d.band(0.2, 4.55, 0.5, 3.75, fill="#F4F7F8", label="Released research table (no names)")
    d.band(5.45, 9.8, 0.5, 3.75, fill="#F4F7F8", label="Public register (no diagnoses)")
    left = [("birth year", 1.0, PALE), ("sex", 2.0, PALE), ("area", 2.85, PALE), ("diagnosis", 3.85, SAND)]
    right = [("name", 6.1, SAND), ("birth year", 7.25, PALE), ("sex", 8.3, PALE), ("area", 9.15, PALE)]
    rows_left = [["1961", "F", "131", "sarcoma"], ["1975", "M", "104", "lymphoma"], ["1988", "F", "122", "melanoma"]]
    rows_right = [["R. Example", "1961", "F", "131"], ["T. Sample", "1990", "M", "117"],
                  ["A. Person", "1975", "F", "104"]]
    for cols, rows in ((left, rows_left), (right, rows_right)):
        for j, (name, x, fill) in enumerate(cols):
            w = 1.25 if name in ("name", "diagnosis") else 0.95 if name == "birth year" else 0.7
            d.box(x, 3.0, name, w=w, h=0.42, fill=fill, bold=True, size=7)
            for i, row in enumerate(rows):
                d.note(x, 2.4 - 0.5 * i, row[j], size=7.5, color=INK)
    d.ax.annotate("", (5.5, 2.4), (4.5, 2.4), arrowprops=dict(arrowstyle="<|-|>", color=COPPER, lw=1.4))
    d.note(5.0, 2.72, "unique\nmatch", color=COPPER, size=7, bold=True)
    d.note(2.4, 0.82, "quasi-identifiers: birth year, sex, area", color=TEAL, size=7.5)
    d.note(7.6, 0.82, "the same three columns, with a name", color=TEAL, size=7.5)
    d.note(5, 0.2, "Joining on the shared columns attaches a name to a diagnosis; "
                   "neither table alone contains both.", size=7.5, italic=True)
    d.save("ch26-linkage")


def laplace():
    """Figure 26.2: the Laplace mechanism on neighboring datasets, and its cost."""
    fig, (left, right) = new_figure(2.7, ncols=2)
    x = np.linspace(64, 83, 600)
    eps = np.log(2)

    def density(center, e):
        return e / 2 * np.exp(-e * np.abs(x - center))
    left.plot(x, density(73, eps), color=TEAL, label="count is 73")
    left.plot(x, density(74, eps), color=COPPER, ls="--", label="count is 74")
    left.set(xlabel="Released value", ylabel="Probability density", title="Two neighboring datasets",
             ylim=(0, 0.42))
    left.legend(loc="upper left")
    left.text(82.8, 0.21, "ratio of the\ncurves never\nexceeds 2", ha="right", fontsize=7.5, color=GREY)
    e = np.linspace(0.1, 2, 200)
    right.plot(e, np.sqrt(2) / e, color=NAVY)
    for point in (0.25, 1.0):
        sd = np.sqrt(2) / point
        right.plot([point], [sd], "o", color=COPPER)
        right.annotate(f"ε = {point:g}: sd {sd:.2f}", (point, sd), (point + 0.18, sd + 1.6), fontsize=7.5,
                       color=INK, arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
    right.set(xlabel="Privacy parameter ε", ylabel="Standard deviation of the noise",
              title="Stronger privacy, more noise", ylim=(0, 15))
    save(fig, "ch26-laplace")


def fed_round():
    """Figure 26.3: one round of federated averaging."""
    d = Diagram(10, 4.4)
    server = d.box(5, 3.75, "Coordinator: holds global weights $w$\n3. averages returns with weights $n_k/N$", w=4.3, h=0.8,
                   fill=PALE, edge=TEAL, bold=True, size=7.5)
    xs, sizes = [1.75, 5, 8.25], ["600", "300", "100"]
    for i, (x, n) in enumerate(zip(xs, sizes), start=1):
        d.band(x - 1.45, x + 1.45, 0.35, 2.3, fill="#F4F7F8")
        site = d.box(x, 1.75, f"Hospital {i}\n$n_{i}$ = {n} patients", w=2.4, h=0.75)
        d.note(x, 0.85, "trains locally for $E$ steps\nrecords never leave", size=7.2)
        d.arrow(server, site, color=TEAL, curve=0.12)
        d.arrow(site, server, color=COPPER, curve=0.12, dashed=True)
    d.note(1.5, 3.1, "1. send $w$", color=TEAL, bold=True)
    d.note(8.5, 3.1, "2. return $w_k$", color=COPPER, bold=True)
    d.note(5, 0.14, "Raw records stay in each hospital; model weights travel in both directions.", size=7.5,
           italic=True)
    d.save("ch26-fed-round")


def local_steps():
    """Figure 26.4: local progress and global disagreement (two-site example)."""
    fig, ax = new_figure(2.9)
    x = np.arange(11)
    results = []
    for steps in (1, 2, 6):
        w = [0.0]
        for _ in range(10):
            a = b = w[-1]
            for _ in range(steps):
                a -= 0.2 * a                 # site A: loss w^2 / 2
                b -= 0.2 * 4 * (b - 2)       # site B: loss 2 (w - 2)^2
            w.append((a + b) / 2)
        results.append((w, f"{steps} local step" + ("s" if steps > 1 else "") + " per round"))
    curves(ax, x, results, "lower right")
    for (w, _), marker in zip(results, "osD"):
        ax.plot(x, w, marker, color=INK, ms=2.8)
    ax.axhline(1.6, color=INK, ls="-.", lw=1)
    ax.text(0.15, 1.63, "pooled optimum, w = 1.6", fontsize=7.5, color=GREY)
    ax.set(xlabel="Completed communication rounds", ylabel="Global parameter w", ylim=(0, 1.78), xlim=(0, 10))
    save(fig, "ch26-local-steps")


def masks():
    """Figure 26.5: pairwise masks cancel in the sum."""
    d = Diagram(10, 3.3)
    a = d.box(1.6, 2.55, "Site A\nupdate 0.4", w=2.2, h=0.75)
    b = d.box(1.6, 1.5, "Site B\nupdate 0.1", w=2.2, h=0.75)
    c = d.box(1.6, 0.45, "Site C\nupdate −0.2", w=2.2, h=0.75)
    sa = d.box(5.0, 2.55, "sends 0.4 + 7.3 − 2.1 = 5.6", w=3.3, h=0.6, fill=SAND, edge=COPPER, size=7.5)
    sb = d.box(5.0, 1.5, "sends 0.1 − 7.3 + 4.8 = −2.4", w=3.3, h=0.6, fill=SAND, edge=COPPER, size=7.5)
    sc = d.box(5.0, 0.45, "sends −0.2 + 2.1 − 4.8 = −2.9", w=3.3, h=0.6, fill=SAND, edge=COPPER, size=7.5)
    total = d.box(8.6, 1.5, "Coordinator\nsum = 0.3\n\nmasks cancel", w=2.1, h=1.5, fill=PALE, edge=TEAL)
    for s, t in ((a, sa), (b, sb), (c, sc)):
        d.arrow(s, t)
        d.arrow(t, total)
    d.note(5.0, 3.1, "pairwise secret masks: A–B 7.3, A–C 2.1, B–C 4.8", color=COPPER, bold=True)
    d.save("ch26-masks")


if __name__ == "__main__":
    linkage()
    laplace()
    fed_round()
    local_steps()
    masks()
