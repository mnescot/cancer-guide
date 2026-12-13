"""Routing, pagination, and unintended weighting in Chapter 30."""
from style import Diagram, HERE, NAVY, TEAL, INK, GREY, COPPER, PALE, SAND, RULE

# A pair of review paths. The synthetic workspace has no clinical records.
d = Diagram(width=10, height=4.45)
d.band(.05, 7.15, 2.32, 4.41, PALE, "Public research question")
d.band(.05, 7.15, .05, 2.14, SAND, "Teaching repository")
terms = d.box(1.21, 3.17, "Public terms\nand identifiers", w=1.95)
skill = d.box(3.6, 3.17, "Selected\nplugin skill", w=1.86)
source = d.box(5.97, 3.17, "Evidence from\npublic sources", w=1.95)
raw = d.box(1.21, .9, "Synthetic\nobservations", w=1.95)
code = d.box(3.6, .9, "Codex edits\nand runs tests", w=1.86)
results = d.box(5.97, .9, "Versioned\ncalculation", w=1.95)
review = d.box(8.63, 2.04, "Reviewer\nchecks scope\nand evidence", w=2.35,
               h=1.3, fill=NAVY, color="white", bold=True)
for a, b in [(terms, skill), (skill, source), (raw, code), (code, results),
             (source, review), (results, review)]:
    d.arrow(a, b)
d.note(8.63, .84, "Decision memo", bold=True, color=NAVY)
d.save("ch30-boundary")

d = Diagram(width=10, height=3.86)
for row, (label, lead, count) in enumerate([
        ("Source matches", "6 identified", 6), ("First page", "3 returned", 3),
        ("Compact preview", "3 displayed", 3)]):
    y = 3.33 - row * 1.05
    d.note(.1, y, label, color=NAVY, ha="left", bold=True, size=8.3)
    for i in range(6):
        shown = i < count
        x = 3.04 + .85 * i
        d.box(x, y, f"R{i+1}" if shown else "–", w=.68, h=.68,
              fill=PALE if shown else "white", edge=TEAL if shown else RULE,
              color=INK if shown else GREY, bold=shown)
    d.note(9.85, y, lead, color=INK, ha="right", size=8.2)
d.note(5, .33, "A complete preview of one page can omit half of a search.",
       color=COPPER, size=8.6, bold=True)
d.save("ch30-pages")

d = Diagram(width=10, height=4.66)
d.note(4.38, 4.29, "One vote per report", bold=True, color=NAVY, size=8.6)
d.note(8.06, 4.29, "One vote per trial", bold=True, color=NAVY, size=8.6)
for y, label, pairs in [
    (3.02, "First page", [("A, A, B", -16/3), ("A, B", -3)]),
    (1.05, "Both pages", [("A, A, B, C", -2), ("A, B, C", 2/3)])]:
    d.note(.1, y, label, bold=True, ha="left", color=NAVY, size=8.8)
    for x, (names, value) in zip([4.38, 8.06], pairs):
        final = x > 6 and y < 2
        d.box(x, y, "", w=3.34, h=1.66, edge=TEAL if final else GREY,
              fill=PALE if final else "white")
        d.note(x, y+.36, names, color=INK, size=8.3)
        label_value = f"{value:+.2f}".replace("-", "−")
        d.note(x, y-.26, label_value + " points", bold=True,
               size=10.3, color=TEAL if final else INK)
d.save("ch30-weights")

# Matplotlib leaves trailing spaces on wrapped SVG path coordinates.
for name in ("boundary", "pages", "weights"):
    path = HERE / f"ch30-{name}.svg"
    path.write_text("".join(line.rstrip() + "\n" for line in path.read_text().splitlines()))
