"""Figures for Chapter 2, Machine Learning Foundations for Oncology."""
import numpy as np
from style import (COPPER, FAINT, GOLD, GREY, INK, NAVY, PALE, PLUM, SAND, SKY, TEAL,
                   Diagram, curves, new_figure, save)


def workflow():
    """Figure 2.1: the supervised learning workflow."""
    d = Diagram(10, 3.6)
    d.band(0.2, 6.55, 1.75, 3.45, label="Development")
    d.band(6.75, 9.8, 1.75, 3.45, fill=SAND, label="Evaluation")
    a = d.box(1.25, 2.45, "Training\nexamples\n(x, y)", w=1.6, h=1.0)
    b = d.box(3.4, 2.45, "Learning algorithm\nadjusts θ to\nreduce the loss", w=2.0, h=1.0, fill="white")
    c = d.box(5.55, 2.45, "Fitted\nmodel f", w=1.45, h=1.0, fill="white", bold=True)
    e = d.box(8.3, 2.45, "Compare predictions\nwith outcomes on\nheld-out examples", w=2.4, h=1.0, fill="white")
    d.arrow(a, b)
    d.arrow(b, c)
    d.arrow(c, e)
    n = d.box(3.4, 0.75, "New patient: features x", w=2.4, h=0.6, fill="white")
    o = d.box(7.4, 0.75, "Predicted probability", w=2.3, h=0.6, fill="white")
    d.ax.annotate("", (5.55, 1.05), (5.55, 1.93), arrowprops=dict(arrowstyle="-", color=NAVY, lw=1.1, ls="--"))
    d.arrow(n, o, "apply f")
    d.note(0.3, 0.75, "Use", ha="left", bold=True, color=TEAL)
    d.save("ch02-workflow")


def logistic():
    """Figure 2.2: the logistic function and the log loss."""
    fig, (left, right) = new_figure(2.6, ncols=2)
    z = np.linspace(-6, 6, 200)
    left.plot(z, 1 / (1 + np.exp(-z)), color=TEAL)
    left.axhline(0.5, color=FAINT, lw=0.8)
    left.axvline(0, color=FAINT, lw=0.8)
    left.plot([-1.5], [1 / (1 + np.exp(1.5))], "o", color=COPPER, markersize=4)
    left.annotate("z = -1.5\np = 0.18", (-1.5, 0.18), (-5.6, 0.5), fontsize=7.5, color=COPPER,
                  arrowprops=dict(arrowstyle="-", color=COPPER, lw=0.8))
    left.set(xlabel="Score z (log-odds)", ylabel="Probability p = σ(z)", title="Logistic function",
             ylim=(0, 1))
    p = np.linspace(0.005, 0.995, 300)
    curves(right, p, [(-np.log(p), "event occurred (y = 1)"), (-np.log(1 - p), "no event (y = 0)"),
                      ((1 - p) ** 2, "squared error, y = 1")], loc="upper center")
    right.set(xlabel="Predicted probability", ylabel="Loss", title="Loss for one patient", ylim=(0, 5))
    save(fig, "ch02-logistic")


def overfitting():
    """Figure 2.3: training and test loss as uninformative features are added."""
    extra = [0, 10, 40, 120]
    train, test = [0.431, 0.409, 0.299, 0.0005], [0.430, 0.459, 0.691, 5.899]
    fig, ax = new_figure(2.6, width=4.6)
    x = np.arange(4)
    ax.plot(x, train, "o-", color=TEAL, label="training data (200 patients)")
    ax.plot(x, test, "s--", color=COPPER, label="held-out data (2,000 patients)")
    ax.set_yscale("log")
    ax.set(xticks=x, xticklabels=[str(e) for e in extra], xlabel="Uninformative features added to the model",
           ylabel="Log loss (log scale)", ylim=(3e-4, 12))
    ax.annotate("perfect fit to training data,\nuseless predictions", (3, 5.9), (1.15, 3.2), fontsize=7.5,
                color=GREY, arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
    ax.legend(loc="lower left")
    save(fig, "ch02-overfitting")


def calibration():
    """Figure 2.4: same discrimination, different calibration."""
    fig, (left, right) = new_figure(2.75, ncols=2)
    pred = [0.038, 0.102, 0.195, 0.335, 0.629]
    obs = [0.030, 0.083, 0.175, 0.352, 0.623]
    over = [0.000, 0.002, 0.016, 0.131, 0.743]
    for ax, x, title, note in [(left, pred, "Fitted model", "AUC 0.82\nBrier 0.138"),
                               (right, over, "Overconfident version", "AUC 0.82\nBrier 0.161")]:
        ax.plot([0, 1], [0, 1], color=GREY, lw=0.9, ls=":")
        ax.plot(x, obs, "o-", color=TEAL if ax is left else COPPER, markersize=4)
        ax.set(xlim=(0, 0.8), ylim=(0, 0.8), xlabel="Mean predicted probability", title=title)
        ax.set_aspect("equal")
        ax.text(0.04, 0.76, note, fontsize=7.5, color=INK, va="top")
    left.set_ylabel("Observed event rate")
    left.text(0.5, 0.38, "perfect\ncalibration", fontsize=7, color=GREY)
    right.annotate("predicts 1.6%,\n17.5% have events", (0.016, 0.175), (0.2, 0.05), fontsize=7, color=GREY,
                   arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
    save(fig, "ch02-calibration")


def network():
    """Figure 2.5: from logistic regression to a neural network."""
    fig, (left, right) = new_figure(2.5, ncols=2, grid=False)
    for ax in (left, right):
        ax.set(xlim=(0, 10), ylim=(0, 6))
        ax.axis("off")

    def layer(ax, x, ys, color, labels=None):
        for i, y in enumerate(ys):
            ax.plot(x, y, "o", markersize=13, markerfacecolor="white", markeredgecolor=color, markeredgewidth=1.3)
            if labels:
                ax.text(x, y, labels[i], ha="center", va="center", fontsize=7, color=INK)

    def connect(ax, x0, ys0, x1, ys1):
        for a in ys0:
            for b in ys1:
                ax.plot([x0 + 0.45, x1 - 0.45], [a, b], color=FAINT, lw=0.8, zorder=0)

    ins = [4.6, 3.0, 1.4]
    connect(left, 2, ins, 7, [3.0])
    layer(left, 2, ins, NAVY, ["x₁", "x₂", "x₃"])
    layer(left, 7, [3.0], TEAL, ["σ"])
    left.text(8.0, 3.0, "p", fontsize=9, va="center")
    left.text(5, 5.6, "Logistic regression", ha="center", fontsize=8.5, fontweight="bold", color=NAVY)
    left.text(4.5, 0.35, "one weighted sum, one sigmoid", ha="center", fontsize=7.2, color=GREY)
    hid = [5.0, 3.8, 2.6, 1.4]
    connect(right, 1.5, ins, 5, hid)
    connect(right, 5, hid, 8.3, [3.0])
    layer(right, 1.5, ins, NAVY, ["x₁", "x₂", "x₃"])
    layer(right, 5, hid, COPPER, ["h₁", "h₂", "h₃", "h₄"])
    layer(right, 8.3, [3.0], TEAL, ["σ"])
    right.text(9.3, 3.0, "p", fontsize=9, va="center")
    right.text(5, 5.75, "Network with one hidden layer", ha="center", fontsize=8.5, fontweight="bold", color=NAVY)
    right.text(5, 0.35, "each h is a weighted sum passed through a nonlinearity", ha="center", fontsize=7.2,
               color=GREY)
    save(fig, "ch02-network")


def foundation():
    """Figure 2.6: pretraining and adaptation of a foundation model."""
    d = Diagram(10, 3.9)
    d.band(0.2, 4.55, 0.3, 3.7, label="Pretraining (once, by the model developer)")
    d.band(4.8, 9.8, 0.3, 3.7, fill=SAND, label="Adaptation (by you, for each task)")
    a = d.box(1.3, 2.35, "Large unlabeled\ncorpus: images,\ntext, molecular\nprofiles", w=1.75, h=1.3)
    b = d.box(3.4, 2.35, "Self-supervised\nobjective:\npredict hidden\nparts", w=1.75, h=1.3, fill="white")
    d.arrow(a, b)
    c = d.box(5.85, 2.35, "Pretrained\nencoder\n(foundation\nmodel)", w=1.6, h=1.3, fill="white", bold=True)
    d.arrow(b, c)
    opts = [("Zero-shot: use as is", 3.05), ("Linear probe: train a new head", 2.35),
            ("Fine-tune: update the weights", 1.65)]
    for text, y in opts:
        o = d.box(8.3, y, text, w=2.75, h=0.52, fill="white", size=6.8)
        d.arrow(c, o)
    d.note(2.35, 0.85, "What was in this corpus?\nYou usually cannot inspect it.", color=COPPER, size=7.3, italic=True)
    d.note(7.3, 0.85, "A few hundred to a few thousand\nlabeled examples from your setting", size=7.3, italic=True)
    d.save("ch02-foundation")


def questions():
    """Figure 2.7: three kinds of question and what each requires."""
    d = Diagram(10, 2.9)
    cols = [("Describe", "What happened?", "How many patients were\nreadmitted last year?", "Complete, well-defined\ndata", TEAL),
            ("Predict", "What will happen?", "Who is likely to be\nreadmitted this week?", "Features known in advance;\nstable conditions", SKY),
            ("Intervene", "What if we act?", "Would a call prevent\nthis readmission?", "A comparison of actions:\nexperiment or assumptions", COPPER)]
    boxes = []
    for i, (name, q, example, needs, color) in enumerate(cols):
        x = 1.75 + i * 3.25
        boxes.append(d.box(x, 2.35, "", w=2.7, h=0.8, edge=color, fill="white"))
        d.note(x, 2.5, name, bold=True, color=color, size=9)
        d.note(x, 2.2, q, size=7.5)
        d.note(x, 1.4, example, size=7.2, italic=True)
        d.note(x, 0.6, "Needs: " + needs, size=7.2, color=INK)
    for a, b in zip(boxes, boxes[1:]):
        d.arrow(a, b)
    d.ax.plot([0.3, 9.7], [1.0, 1.0], color=FAINT, lw=0.8)
    d.save("ch02-questions")


if __name__ == "__main__":
    workflow()
    logistic()
    overfitting()
    calibration()
    network()
    foundation()
    questions()
