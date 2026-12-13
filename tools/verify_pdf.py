"""Render every page and check navigation against the manuscript and local files."""
from pathlib import Path
from urllib.parse import urlsplit
import pymupdf
import re

root = Path(__file__).resolve().parents[1]
book = pymupdf.open(root / "AI-for-Cancer-Research-and-Clinical-Care.pdf")
contents = book.get_toc()
chapters = {int(t[:2]):page for level,t,page in contents
            if level == 1 and re.match(r"^\d\d   ", t)}
assert len(contents) == len(book) and set(chapters) == set(range(1, 27))
assert [p for _,_,p in contents] == list(range(1,len(book)+1))
lab_links, local, external, targets = set(), 0, 0, set()
for page in book:
    text = page.get_text()
    assert text.strip() and "\ufffd" not in text, page.number
    assert page.get_pixmap(matrix=pymupdf.Matrix(.5,.5)).width == 252
    for span in page.get_texttrace():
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
                lab_links.add(f)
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
    assert len(headings)>=3 and set(headings).issubset(within), n
assert "effective sample size is 64" in " ".join(" ".join(p.get_text() for p in book).split())
print(len(book),"pages rendered,",local,"internal links,",external,"HTTPS links,",
      len(lab_links),"distinct notebook paths")
print("Remote URLs were checked for structure only.")
