"""Figures for Chapter 29, Using Claude Science."""
from style import COPPER, GREY, NAVY, PALE, SAND, TEAL, Diagram


def dataflow():
    """Figure 29.1: where code runs and where data travels."""
    d = Diagram(10, 4.6)
    d.band(0.2, 3.1, 0.3, 4.3, label="You")
    d.band(3.5, 6.5, 0.3, 4.3, fill=SAND)
    d.note(3.65, 4.1, "Anthropic", color=COPPER, bold=True, ha="left")
    d.band(6.9, 9.8, 0.3, 4.3, label="Third parties")
    chat = d.box(1.65, 3.2, "Chat: prompts,\nattached files", w=2.3, h=0.85)
    own = d.box(1.65, 1.15, "Your own compute\n(laptop, server,\ncluster)", w=2.3, h=1.15,
                edge=TEAL)
    model = d.box(5.0, 3.2, "Claude model\n(inference)", w=2.3, h=0.85, edge=COPPER)
    cloud = d.box(5.0, 1.15, "Cloud sandbox\n(default place\ncode runs)", w=2.3, h=1.15,
                  edge=COPPER)
    dbs = d.box(8.35, 3.2, "Public databases\nvia connectors", w=2.3, h=0.85)
    gpu = d.box(8.35, 1.15, "Cloud GPU or\nmodel services\nyou connect", w=2.3, h=1.15)
    d.arrow(chat, model, "conversation")
    d.arrow(model, dbs, "queries")
    d.arrow(model, cloud)
    d.arrow(model, own, curve=0.0, dashed=True)
    d.note(8.35, 2.2, "jobs and data go directly\nfrom your compute", size=7, italic=True)
    d.note(1.65, 2.2, "files are read in place;\nwhat the model reads\nis sent as conversation", size=7,
           italic=True)
    d.save("ch29-dataflow")


def loop():
    """Figure 29.2: the verification loop around an agent-run analysis."""
    d = Diagram(10, 3.5)
    labels = [("Question and\nanalysis plan", PALE, TEAL, "you write and\napprove it"),
              ("Agent runs\nthe analysis", "white", NAVY, "code, data,\nenvironment logged"),
              ("Artifact with\nprovenance", "white", NAVY, "figure, table,\nnotebook"),
              ("Reviewer:\nclaims vs record", "white", NAVY, "reported = ran?\ncitations resolve?"),
              ("Independent\nchecks", SAND, COPPER, "right method?\nright data?\nreproduces?")]
    boxes = []
    for i, (text, fill, edge, sub) in enumerate(labels):
        x = 1.05 + i * 1.98
        boxes.append(d.box(x, 2.55, text, w=1.72, h=0.85, fill=fill, edge=edge, bold=i in (0, 4),
                           size=7.6))
        d.note(x, 1.5, sub, size=7.2)
    for a, b in zip(boxes, boxes[1:]):
        d.arrow(a, b)
    d.note(3.9, 0.45, "automated: checks consistency with what ran", color=NAVY, bold=True)
    d.note(8.75, 0.45, "human: checks validity", color=COPPER, bold=True)
    d.arrow((8.97, 0.75, 0.1, 0.1), (1.05, 0.75, 0.1, 0.1), color=GREY, dashed=True)
    d.note(5.0, 0.95, "revise", size=7)
    d.save("ch29-loop")


if __name__ == "__main__":
    dataflow()
    loop()
