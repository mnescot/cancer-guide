"""Figures for Chapter 13, Language Models for Clinical Text."""
import numpy as np
from style import (COPPER, FAINT, GREY, NAVY, PALE, SAND, TEAL, Diagram,
                   new_figure, save)


def next_token():
    """Figure 13.1: temperature reshapes one next-token distribution."""
    tokens = ["recurrence", "metastasis", "disease"]
    logits = np.array([2.0, 1.0, 0.0])
    fig, ax = new_figure(2.5)
    x = np.arange(3)
    styles = [(0.5, NAVY), (1.0, "#7FBFB4"), (2.0, "white")]
    for i, (t, color) in enumerate(styles):
        p = np.exp(logits / t) / np.exp(logits / t).sum()
        bars = ax.bar(x + (i - 1) * 0.27, p, 0.25, color=color, edgecolor=NAVY, linewidth=0.7,
                      label=f"temperature {t:g}")
        for xi, v in zip(bars, p):
            ax.text(xi.get_x() + xi.get_width() / 2, v + 0.015, f"{v:.2f}", ha="center", fontsize=7)
    ax.set(xticks=x, xticklabels=[f"“{t}”\nlogit {v:g}" for t, v in zip(tokens, logits)], ylim=(0, 1),
           ylabel="Probability of being the next token",
           title="Candidates to follow “No evidence of …”")
    ax.legend(loc="upper right")
    save(fig, "ch13-next-token")


def pipeline():
    """Figure 13.2: an evidence-bound retrieval-augmented pipeline."""
    d = Diagram(10, 4.5)
    d.band(0.1, 9.9, 2.5, 4.4, fill="#F4F7F8", label="Application code (deterministic, testable)")
    d.band(3.2, 8.65, 0.15, 2.2, fill=SAND)
    d.note(3.35, 2.0, "Language model (probabilistic)", color=COPPER, bold=True, ha="left")
    w = 1.7
    q = d.box(1.05, 3.3, "Question,\nauthenticated\nuser, patient", w=w, h=1.1)
    f = d.box(3.0, 3.3, "Scope filter:\npatient, access,\ndate, edition", w=w, h=1.1, fill=PALE, edge=TEAL)
    r = d.box(4.95, 3.3, "Retrieve:\nlexical + dense,\nfuse, keep top k", w=w, h=1.1, fill=PALE, edge=TEAL)
    v = d.box(6.9, 3.3, "Verify:\nquote exists?\nsupports claim?", w=w, h=1.1, fill=PALE, edge=TEAL)
    out = d.box(8.85, 3.3, "Release with\ncitations,\nor abstain", w=w, h=1.1)
    d.box(5.925, 0.95, "Read the passages and draft typed claims,\neach with an exact quoted span", w=4.6, h=0.9,
          edge=COPPER)
    d.arrow(q, f)
    d.arrow(f, r)
    d.arrow(v, out)
    d.arrow(r, (4.95, 0.95, 0.1, 0.9))
    d.arrow((6.9, 0.95, 0.1, 0.9), v)
    d.note(4.85, 2.32, "passages\n(untrusted data)", size=7, ha="right")
    d.note(7.0, 2.32, "claims\n+ citations", size=7, ha="left")
    d.note(1.6, 1.3, "Before any question:\nsplit documents by section,\nkeep headers, versions\nand offsets; build indexes",
           size=7.2)
    d.note(9.3, 1.3, "A person\nreviews\nwhat is\nreleased", size=7.2, italic=True)
    d.save("ch13-pipeline")


def quotation():
    """Figure 13.3: a quotation can be genuine and still not support the claim."""
    d = Diagram(10, 3.5)
    d.note(5, 3.25, "Draft claim: “The patient has condition Z.”", bold=True, color=NAVY, size=8.5)
    rows = [("Family history of condition Z.", "not enough evidence\n(wrong experiencer)", SAND, COPPER),
            ("No evidence of condition Z.", "contradicted\n(negated)", SAND, COPPER),
            ("Condition Z confirmed.", "supported", PALE, TEAL)]
    d.note(2.1, 2.78, "Cited sentence (quoted span underlined)", size=7.5, bold=True)
    d.note(5.55, 2.78, "Quotation check", size=7.5, bold=True)
    d.note(8.3, 2.78, "Support check", size=7.5, bold=True)
    for i, (sentence, verdict, fill, edge) in enumerate(rows):
        y = 2.15 - i * 0.85
        d.box(2.1, y, sentence, w=3.6, h=0.62)
        start = sentence.lower().index("condition z")
        # underline the quoted span using the monospace-free approximation of text width
        width = 0.0605
        left = 2.1 - len(sentence) * width / 2 + start * width
        d.ax.plot([left, left + 11 * width], [y - 0.14, y - 0.14], color=COPPER, lw=1.4)
        d.box(5.55, y, "passes: exact span,\nright patient, released", w=2.3, h=0.62, fill=PALE, edge=TEAL, size=7.3)
        d.box(8.3, y, verdict, w=2.6, h=0.62, fill=fill, edge=edge, size=7.3)
    d.save("ch13-quotation")


def cascade():
    """Figure 13.4: the denominators of a retrieve-and-read cascade."""
    fig, ax = new_figure(2.5, grid=False)
    stages = [("All adjudicated questions", 200, FAINT), ("Authorized source exists", 180, "#BFD9D6"),
              ("Supporting passage retrieved", 144, "#7FBFB4"), ("Claim correct and supported", 126, TEAL)]
    for i, (name, n, color) in enumerate(stages):
        ax.barh(-i, n, 0.62, color=color, edgecolor=NAVY, linewidth=0.8)
        if i < 3:
            ax.text(n + 3, -i, f"{n}", va="center", fontsize=8.5, fontweight="bold")
        ax.text(3, -i, name, va="center", fontsize=8, color="white" if i == 3 else NAVY)
    ax.barh(-3, 20, 0.62, left=126, color="white", edgecolor=COPPER, linewidth=0.9)
    ax.text(121, -3, "126", va="center", ha="right", fontsize=8.5, fontweight="bold", color="white")
    ax.text(136, -3, "+20", va="center", ha="center", fontsize=7.5, color=COPPER)
    ax.text(150, -3, "correct\nabstentions", va="center", fontsize=7, color=COPPER)
    notes = ["", "180/200 = 0.90 answerable", "144/180 = 0.80 retrieval recall", "126/144 = 0.875 reading accuracy"]
    for i, text in enumerate(notes):
        ax.text(215, -i, text, va="center", fontsize=7.5, color=GREY)
    ax.set(xlim=(0, 325), ylim=(-3.5, 0.5), xlabel="Number of questions")
    ax.set_yticks([])
    ax.set_xticks([0, 50, 100, 150, 200])
    ax.spines["left"].set_visible(False)
    save(fig, "ch13-cascade")


def release():
    """Figure 13.5: withholding low-scoring drafts trades coverage for support."""
    rng = np.random.default_rng(13)            # same draws as recipe_cascade.py
    supported = rng.random(300) < 0.75
    score = np.where(supported, rng.beta(5, 2, 300), rng.beta(2, 3, 300))
    thresholds = np.linspace(0, 0.85, 86)
    coverage = np.array([(score >= t).mean() for t in thresholds])
    among = np.array([supported[score >= t].mean() for t in thresholds])
    fig, ax = new_figure(2.7)
    ax.plot(thresholds, among, color=TEAL, linestyle="-", label="supported among released")
    ax.plot(thresholds, coverage, color=COPPER, linestyle="--", label="fraction of drafts released")
    ax.plot(thresholds, coverage * among, color=NAVY, linestyle=":", label="released and supported, of all drafts")
    for t in (0.5, 0.7):
        ax.axvline(t, color=GREY, lw=0.7)
    ax.set(xlabel="Release threshold on the checker score", ylabel="Fraction", ylim=(0, 1.02), xlim=(0, 0.85))
    ax.legend(loc="lower left")
    save(fig, "ch13-release")


if __name__ == "__main__":
    next_token()
    pipeline()
    quotation()
    cascade()
    release()
