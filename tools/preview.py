"""Render pages of a PDF (or an SVG figure) to PNG so they can be inspected.

    python tools/preview.py build/draft-ch07.pdf 3 4 5     -> build/preview/draft-ch07-p3.png ...
    python tools/preview.py manuscript/figures/ch07-km.svg -> build/preview/ch07-km.png
"""
import sys
from pathlib import Path
import pymupdf

src = Path(sys.argv[1])
out = Path(__file__).resolve().parents[1] / "build" / "preview"
out.mkdir(parents=True, exist_ok=True)
doc = pymupdf.open(src)
pages = [int(a) for a in sys.argv[2:]] or range(1, len(doc) + 1)
for n in pages:
    name = out / (f"{src.stem}.png" if src.suffix == ".svg" else f"{src.stem}-p{n}.png")
    doc[n - 1].get_pixmap(dpi=110).save(name)
    print(name)
