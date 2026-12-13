"""Render every page and check navigation against the manuscript and local files."""
from pathlib import Path
from urllib.parse import urlsplit
import pymupdf
import re
from evidence import read_evidence

root = Path(__file__).resolve().parents[1]
book = pymupdf.open(root / "AI-for-Cancer-Research-and-Clinical-Care.pdf")
contents = book.get_toc()
sources = [r.split("|") for r in (root/"manuscript/sources.tsv").read_text().splitlines()]
statuses = read_evidence(sources)
bibliography = {}
cited = set()
for page in book:
    if not contents[page.number][1].startswith("Sources "):
        continue
    uris = [a["uri"] for a in page.get_links() if a["kind"] == pymupdf.LINK_URI]
    for mark, reading in zip(uris[::2], uris[1::2], strict=True):
        n = len(bibliography)+1
        key, _, target = sources[n-1]
        assert mark.endswith("/REFERENCES.md#ref-"+key.lower()), key
        assert reading == "https://"+target, key
        assert f"[{n}]\n{statuses[key]}" in page.get_text(), key
        bibliography[n] = page.number + 1
assert len(bibliography) == len(sources)

chapters = {int(t[:2]):page for level,t,page in contents
            if level == 1 and re.match(r"^\d\d   ", t)}
assert len(contents) == len(book) and set(chapters) == set(range(1, 27))
assert [p for _,_,p in contents] == list(range(1,len(book)+1))
lab_links, local, external, targets = set(), 0, 0, set()
for page in book:
    text = page.get_text()
    assert text.strip() and "\ufffd" not in text, page.number
    assert page.get_pixmap(matrix=pymupdf.Matrix(.5,.5)).width == 252
    # Compare printed citation numbers to the actual destinations, including lab readings.
    if page.number+1 < min(bibliography.values()):
        spans = (s for b in page.get_text("dict", flags=0)["blocks"]
                 for line in b.get("lines", []) for s in line["spans"])
        links = page.get_links()
        for item in spans:
            match = re.fullmatch(r"\[(\d+)\]", item["text"].strip())
            if not match or "Mono" in item["font"]:
                continue
            number = int(match[1])
            cited.add(number)
            hits = {int(a["page"]) + (a["kind"] == pymupdf.LINK_GOTO)
                    for a in links if "page" in a and a["from"].intersects(item["bbox"])}
            assert hits == {bibliography[number]}, (page.number+1, number, hits)
    for span in page.get_texttrace():
        if "Mono" in span["font"]:
            assert span["size"] >= 8, (page.number,span["size"])

        assert all(char[1] != 0 for char in span["chars"]), (page.number, span)
        x0,y0,x1,y1=span["bbox"]
        assert x0>=0 and y0>=0 and x1<=504.2 and y1<=684, (page.number, span)
    for a in page.get_links():
        if a["kind"] == pymupdf.LINK_URI:
            u=urlsplit(a["uri"])
            assert u.scheme=="https" and u.hostname, u
            external+=1
            if "/blob/main/" in u.path:
                f = u.path.split("/blob/main/")[1]
                assert (root/f).is_file()
                if f.endswith("/lab.ipynb"):
                    lab_links.add(f)
                else:
                    assert f in {"REVIEW.md", "REFERENCES.md"}
        else:
            target=int(a["page"])+(a["kind"]==pymupdf.LINK_GOTO)
            assert 1<=target<=len(book), a
            if contents[page.number][1].startswith("Contents "):
                targets.add(target)
            local+=1
for n,p in chapters.items():
    title=(root/f"manuscript/{n:02}.md").read_text().splitlines()[0][2:]
    assert title in book[p-1].get_text() and p in targets, title
    assert f"companion/ch{n:02}/lab.ipynb" in lab_links
assert len(lab_links)==26
assert cited == set(bibliography), set(bibliography) - cited
titles = [t for _,t,_ in contents]
assert all(t in titles for t in ("Preface", "Introduction", "The independent examination",
                                 "Solutions and assessment criteria"))
assert titles.count("Problems and solutions") == 26
assert len([pg for pg in book if pg.get_images()]) == 13
for n,start in chapters.items():
    end=chapters.get(n+1, titles.index("A research record that survives a handoff")+1)
    within=titles[start-1:end-1]
    assert within.count("Problems and solutions")==1
    source=(root/f"manuscript/{n:02}.md").read_text()
    sections=source.split("## In depth")[1].split("### ")[0]
    headings=re.findall("^## (.*)$",sections,re.M)
    assert len(headings)>=4 and set(headings).issubset(within), n
assert "effective sample size is 64" in " ".join(" ".join(p.get_text() for p in book).split())
print(len(book),"pages rendered,",local,"internal links,",external,"HTTPS links,",
      len(lab_links),"distinct notebook paths")
print("Remote URLs were checked for structure only.")
