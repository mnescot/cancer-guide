"""Check the typeset book: structure, links, fonts and leftover markup."""
import re
import sys
import tomllib
from pathlib import Path

import pymupdf

root = Path(__file__).resolve().parents[1]
book = tomllib.loads((root / "manuscript/book.toml").read_text())
pdf = Path(sys.argv[1]) if len(sys.argv) > 1 else root / (
    book["title"].replace(" ", "-") + ".pdf")
doc = pymupdf.open(pdf)
problems = []

chapters = [n for part in book["parts"] for n in part["chapters"]]
outline = [title for _, title, _ in doc.get_toc()]
for n in chapters:
    title = (root / f"manuscript/ch{n:02}.md").read_text().split("\n", 1)[0][2:]
    if not any(title in entry for entry in outline):
        problems.append(f"chapter {n} missing from PDF outline: {title}")
for needed in ["Preface", "Introduction", "Glossary", "References", "Index"]:
    if not any(needed in entry for entry in outline):
        problems.append(f"'{needed}' missing from PDF outline")

text = [page.get_text() for page in doc]
leftovers = [r"\[@\w+", r"(?<!\$)\{\{", r"Stub text", r"<!--", r"\$\$", r"\\tag\{",
             r"\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]", r"\?\?"]
for i, page in enumerate(text, 1):
    for pattern in leftovers:
        if re.search(pattern, page):
            problems.append(f"page {i}: leftover markup matching {pattern}")

unembedded, internal, broken = set(), 0, 0
for i, page in enumerate(doc):
    for font in page.get_fonts(full=True):
        if font[0] and not doc.extract_font(font[0])[3]:
            unembedded.add(font[3])
    for link in page.get_links():
        if link["kind"] in (pymupdf.LINK_GOTO, pymupdf.LINK_NAMED):
            internal += 1
            if link.get("page", 0) < 0 or link.get("page", 0) >= len(doc):
                broken += 1
if unembedded:
    problems.append(f"fonts not embedded: {sorted(unembedded)}")
if broken:
    problems.append(f"{broken} internal links do not resolve")
if internal < 500:
    problems.append(f"only {internal} internal links; cross-references lost?")
blank = [i for i, page in enumerate(doc, 1)
         if not text[i - 1].strip() and not page.get_images()
         and not page.get_drawings()]
if len(blank) > 3:
    problems.append(f"unexpected blank pages: {blank[:10]}")

print(f"{pdf.name}: {len(doc)} pages, {len(outline)} outline entries, "
      f"{internal} internal links")
for p in problems:
    print("PROBLEM:", p)
sys.exit(1 if problems else 0)
