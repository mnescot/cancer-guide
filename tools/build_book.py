"""Typeset the book PDF from the Markdown manuscript.

Pipeline: Markdown (manuscript/) -> pandoc -> one HTML file (build/book.html)
-> headless Chromium (tools/print_pdf.js) -> PDF. The table of contents needs
page numbers, so the PDF is printed twice: the first pass discovers where each
heading lands, the second pass prints the numbers.

Run `python tools/build_book.py`. Use `--html` to stop after writing the HTML,
or `--only 7` to typeset a draft of one chapter as build/draft-ch07.pdf.
"""
import argparse
import html
import json
import re
import subprocess
import sys
import tomllib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from manuscript import (ROOT, MS, Chapter, load_sources, load_chapters,  # noqa: E402
                        split_fences, CITE, slug)

BUILD = ROOT / "build"
PDF = ROOT / "AI-for-Cancer-Research-and-Clinical-Care.pdf"
HTML = BUILD / "book.html"
CALLOUTS = {"NOTE": "Note", "TIP": "Practice tip", "IMPORTANT": "Key idea",
            "WARNING": "Common pitfall", "CAUTION": "Clinical caution"}
PANDOC = ["pandoc", "-f", "gfm+tex_math_dollars+footnotes+smart", "-t", "html5",
          "--katex", "--wrap=none"]


# ---------------------------------------------------------------- Markdown

def blockquotes(text):
    """Turn GitHub alerts and worked examples (both blockquotes) into boxes."""
    out, lines, i = [], text.split("\n"), 0
    while i < len(lines):
        if not lines[i].startswith(">"):
            out.append(lines[i])
            i += 1
            continue
        j = i
        while j < len(lines) and lines[j].startswith(">"):
            j += 1
        body = [re.sub(r"^> ?", "", x) for x in lines[i:j]]
        alert = re.fullmatch(r"\[!(\w+)\]\s*", body[0])
        if alert and alert[1] in CALLOUTS:
            kind = alert[1].lower()
            out += ["", f'<div class="callout {kind}"><div class="label">{CALLOUTS[alert[1]]}</div>',
                    "", *body[1:], "", "</div>", ""]
        elif body[0].startswith("**Worked example"):
            number = re.match(r"\*\*Worked example (\d+\.\d+)", body[0])
            ident = f' id="ex-{number[1].replace(".", "-")}"' if number else ""
            out += ["", f'<div class="example"{ident}>', "", *body, "", "</div>", ""]
        else:
            out += lines[i:j]
        i = j
    return "\n".join(out)


def figures(text):
    def repl(m):
        number, caption, src = m[1], m[2], m[3]
        return (f'\n<figure id="fig-{number.replace(".", "-")}">\n<img src="../manuscript/{src}" alt="Figure {number}">\n'
                f'<figcaption>\n\n**Figure {number}** {caption}\n\n</figcaption>\n</figure>\n')
    return re.sub(r"^!\[Figure (\d+\.\d+|[A-Z]\.\d+)[:.] (.*)\]\(([^)\s]+)\)\s*$", repl, text, flags=re.M)


def citations(text, refnum):
    def repl(m):
        keys = [k.strip().lstrip("@") for k in m[1].split(";")]
        links = ", ".join(f'<a class="cite" href="#ref-{k}">{refnum[k]}</a>' for k in keys)
        return f'<span class="cites">[{links}]</span>'
    return CITE.sub(repl, text)


def prepare(text, refnum):
    """Apply the manuscript conventions that pandoc does not know about."""
    parts = split_fences(text)
    for i in range(0, len(parts), 2):          # even items are prose, odd are code fences
        prose = re.sub(r"^<!-- listing: .* -->\n", "", parts[i], flags=re.M)
        parts[i] = citations(figures(blockquotes(prose)), refnum)
    return "".join(parts)


def pandoc(text, prefix):
    result = subprocess.run(PANDOC + [f"--id-prefix={prefix}-"], input=text, text=True,
                            capture_output=True, check=True)
    return result.stdout


# -------------------------------------------------------------------- HTML

def number_id(kind, number):
    return f"{kind}-{number.replace('.', '-')}"


def decorate(fragment):
    """Add ids and classes to captions, headings and numbered equations."""
    fragment = re.sub(r'<p><strong>(Table|Listing) (\w+\.\d+)</strong>',
                      lambda m: f'<p class="caption {m[1].lower()}-caption" id="{number_id(m[1][:3].lower(), m[2])}"><strong>{m[1]} {m[2]}</strong>',
                      fragment)
    fragment = re.sub(r'<h([234]) id="[^"]*">((\w+\.\d+(?:\.\d+)?) )',
                      lambda m: f'<h{m[1]} id="{number_id("sec", m[3])}"><span class="secnum">{m[3]}</span> ', fragment)
    fragment = re.sub(r'<span class="math display">((?:(?!</span>).)*?\\tag\{(\w+\.\d+)\})',
                      lambda m: f'<span class="math display" id="{number_id("eq", m[2])}">{m[1]}', fragment, flags=re.S)
    fragment = re.sub(r'<p><strong>(\d+\.\d+)</strong>', lambda m: f'<p class="numbered" id="@@{m[1]}"><strong>{m[1]}</strong>', fragment)
    fragment = fragment.replace("<table>", '<div class="tablewrap"><table>').replace("</table>", "</table></div>")
    return fragment


XREF = re.compile(r"\b(Chapters?|Sections?|Figures?|Tables?|Listings?|Equations?|Exercises?|Appendix|Worked example) "
                  r"(\(?[A-Z0-9]+(?:\.\d+)*\)?(?:(?:, | and | or | to |–|, and )\(?\d+(?:\.\d+)*\)?)*)")
KIND = {"Chapter": "ch", "Section": "sec", "Figure": "fig", "Table": "tab", "Listing": "lis",
        "Equation": "eq", "Exercise": "exr", "Appendix": "app", "Worked example": "ex"}


def crossrefs(doc, known, where):
    """Link 'Chapter 7', 'Figure 7.2' and friends, and report dangling ones."""
    missing, depth, out = [], 0, []
    for piece in re.split(r"(<[^>]+>)", doc):
        if piece.startswith("<"):
            tag = re.match(r"</?(\w+)", piece)
            name = tag[1] if tag else ""
            skip = name in {"a", "code", "pre", "h1", "h2", "h3", "h4", "figcaption", "nav"} or \
                'class="math' in piece or 'class="caption' in piece or 'class="numbered"' in piece
            if depth and piece.startswith("</") and name == stack[-1]:
                stack.pop()
                depth -= 1
            elif skip and not piece.startswith("</") and not piece.endswith("/>"):
                if not depth:
                    stack = []
                stack.append("span" if 'class="math' in piece else "p" if "class=" in piece and name == "p" else name)
                depth += 1
            out.append(piece)
            continue
        if depth:
            out.append(piece)
            continue

        def repl(m):
            kind = KIND[m[1].rstrip("s")]

            def one(n):
                raw = n[0].strip("()")
                target = number_id(kind, raw)
                if target not in known:
                    if kind in {"ch", "sec", "fig", "tab", "lis", "eq", "exr", "ex"} and re.fullmatch(r"\d+(\.\d+)*", raw):
                        missing.append(f"{m[1]} {raw}")
                    return n[0]
                return f'<a class="xref" href="#{target}">{n[0]}</a>'
            return m[1] + " " + re.sub(r"\(?[A-Z0-9]+(?:\.\d+)*\)?", one, m[2])
        out.append(XREF.sub(repl, piece))
    if missing:
        print(f"  dangling references in {where}: {sorted(set(missing))}")
    return "".join(out), missing


def chapter_html(ch, refnum):
    """Return (opener, body, solutions) HTML for one chapter."""
    n = ch.number
    body_md = [ch.preamble]
    for title, text in ch.sections:
        if title in ("Learning objectives", "Solutions to selected exercises"):
            continue
        body_md.append(f"## {title}\n{text}")
    body = decorate(pandoc(prepare("\n\n".join(body_md), refnum), f"c{n}"))
    body = re.sub(r'<h2 id="[^"]*">(Summary|Key terms|Exercises|Further reading)</h2>',
                  lambda m: f'<h2 class="endmatter" id="ch-{n}-{slug(m[1])}">{m[1]}</h2>', body)
    # Exercise numbers become link targets; the same numbers in solutions link back.
    head, sep, tail = body.partition(f'id="ch-{n}-exercises"')
    tail = re.sub(r'id="@@(\d+\.\d+)"', lambda m: f'id="{number_id("exr", m[1])}"', tail)
    body = (head + sep + tail).replace(' id="@@', ' data-n="')
    objectives = pandoc(prepare(ch.section("Learning objectives"), refnum), f"o{n}")
    outline = "".join(f'<li><a href="#{number_id("sec", t.split()[0])}"><span class="secnum">{t.split()[0]}</span> '
                      f'{html.escape(t.split(" ", 1)[1])}</a></li>' for t, _ in ch.sections if re.match(r"\d+\.\d+ ", t))
    opener = (f'<section class="opener" id="ch-{n}"><div class="chapnum">Chapter {n}</div>'
              f'<h1 class="chaptitle">{html.escape(ch.title)}</h1>'
              f'<div class="objectives"><h2 class="plain">Learning objectives</h2>{objectives}</div>'
              f'<div class="outline"><h2 class="plain">In this chapter</h2><ul>{outline}</ul></div></section>')
    solutions = ""
    if ch.has("Solutions to selected exercises"):
        solutions = decorate(pandoc(prepare(ch.section("Solutions to selected exercises"), refnum), f"s{n}"))
        solutions = re.sub(r'<p class="numbered" id="@@(\d+\.\d+)"><strong>\1</strong>',
                           lambda m: f'<p class="numbered"><strong><a href="#{number_id("exr", m[1])}">{m[1]}</a></strong>', solutions)
    return opener, body, solutions


def simple_html(path, refnum, prefix):
    text = path.read_text()
    title = re.match(r"# (.*)\n", text)[1]
    return title, decorate(pandoc(prepare(text.split("\n", 1)[1], refnum), prefix))


def page_rule(name, left, right=""):
    esc = lambda s: s.replace("\\", "\\\\").replace('"', '\\"')
    return (f'@page {name} {{ @top-left {{ content: "{esc(left)}"; }} '
            f'@top-right {{ content: "{esc(right)}"; }} }}\n.{name} {{ page: {name}; }}\n')


def build_html(only=None):
    book = tomllib.loads((MS / "book.toml").read_text())
    sources = load_sources()
    refnum = {key: i + 1 for i, (key, *_rest) in enumerate(sources)}
    chapters = load_chapters()
    if only:
        chapters = {n: c for n, c in chapters.items() if n in only}
    with ThreadPoolExecutor(8) as pool:
        rendered = dict(zip(chapters, pool.map(lambda c: chapter_html(c, refnum), chapters.values())))

    rules, main, toc, cited = [], [], [], set()
    for ch in chapters.values():
        cited |= ch.citations
    front = []
    for name in book["front"]:
        title, body = simple_html(MS / name, refnum, slug(name))
        key = slug(Path(name).stem)
        rules.append(page_rule(f"pg-{key}", title))
        front.append(f'<section class="frontmatter pg-{key}"><h1 class="fronttitle" id="{key}">{html.escape(title)}</h1>{body}</section>')
        toc.append((0, title, key))

    solutions = []
    for p, part in enumerate(book["parts"], 1):
        members = [n for n in part["chapters"] if n in chapters]
        if not members:
            continue
        items = "".join(f'<li><span>{n}</span><a href="#ch-{n}">{html.escape(chapters[n].title)}</a></li>' for n in members)
        main.append(f'<section class="part" id="part-{p}"><div class="partnum">Part {roman(p)}</div>'
                    f'<h1 class="parttitle">{html.escape(part["title"])}</h1>'
                    f'<p class="partintro">{html.escape(part["intro"])}</p><ol class="partlist">{items}</ol></section>')
        toc.append((-1, f'Part {roman(p)} · {part["title"]}', f"part-{p}"))
        for n in members:
            ch = chapters[n]
            opener, body, sol = rendered[n]
            rules.append(page_rule(f"pg-ch{n}", f"Chapter {n}", ch.title))
            main.append(opener + f'<section class="chapter pg-ch{n}">{body}</section>')
            toc.append((1, f"{n}", ch.title, f"ch-{n}"))
            toc += [(2, t.split()[0], t.split(" ", 1)[1], number_id("sec", t.split()[0]))
                    for t, _ in ch.sections if re.match(r"\d+\.\d+ ", t)]
            if sol:
                solutions.append(f'<h2 id="sol-{n}">Chapter {n}: {html.escape(ch.title)}</h2>{sol}')

    back = []
    if not only:
        letters = iter("ABCDEFGH")
        for name in book["appendices"]:
            letter = next(letters)
            if name == "@solutions":
                title, body = "Solutions to Selected Exercises", "".join(solutions)
            else:
                title, body = simple_html(MS / name, refnum, f"a{letter}")
            rules.append(page_rule(f"pg-app{letter}", f"Appendix {letter}", title))
            back.append(f'<section class="opener appendix" id="app-{letter}"><div class="chapnum">Appendix {letter}</div>'
                        f'<h1 class="chaptitle">{html.escape(title)}</h1></section>'
                        f'<section class="chapter backmatter pg-app{letter}">{body}</section>')
            toc.append((1, letter, title, f"app-{letter}"))
        terms = sorted({t.lower(): (t, d, n) for n, ch in sorted(chapters.items(), reverse=True)
                        for t, d in ch.key_terms}.values(), key=lambda x: x[0].lower())
        glossary = "".join(f'<p class="gloss"><strong>{pandoc_inline(t)}</strong> {pandoc_inline(d)} '
                           f'<a class="where" href="#ch-{n}">Ch. {n}</a></p>' for t, d, n in terms)
        refs = "".join(f'<p class="ref" id="ref-{key}"><span class="refnum">[{refnum[key]}]</span> '
                       f'{pandoc_inline(cite)} <a class="url" href="https://{url}">{html.escape(url)}</a></p>'
                       for key, cite, url in sources)
        index = "".join(f'<p class="idx"><span>{html.escape(topic)}</span> <span class="dots"></span> ' +
                        ", ".join(f'<a href="#ch-{int(c)}">{int(c)}</a>' for c in nums.split(",")) + "</p>"
                        for topic, nums in (line.split("|") for line in (MS / "index.tsv").read_text().splitlines()))
        for key, title, lead, body, cls in [
                ("glossary", "Glossary", "Each term is defined where it is introduced; the chapter reference points to that discussion.", glossary, "two"),
                ("references", "References", (MS / "references-note.md").read_text().strip(), refs, ""),
                ("topic-index", "Topic Index", "Numbers refer to chapters. In the electronic edition each number links to the chapter opening.", index, "two")]:
            rules.append(page_rule(f"pg-{key}", title))
            back.append(f'<section class="frontmatter backmatter pg-{key}"><h1 class="fronttitle" id="{key}">{title}</h1>'
                        f'<p class="lead">{pandoc_inline(lead)}</p><div class="{cls}">{body}</div></section>')
            toc.append((0, title, key))

    doc = "".join(front) + "".join(main) + "".join(back)
    known = set(re.findall(r'id="([^"]+)"', doc))
    doc, missing = crossrefs(doc, known, "book")
    template = (Path(__file__).parent / "book_template.html").read_text()
    out = (template.replace("{{rules}}", "".join(rules)).replace("{{title}}", html.escape(book["title"]))
           .replace("{{subtitle}}", html.escape(book["subtitle"])).replace("{{edition}}", html.escape(book["edition"]))
           .replace("{{cover}}", (MS / "cover.svg").read_text() if (MS / "cover.svg").exists() else "")
           .replace("{{copyright}}", pandoc(prepare((MS / "copyright.md").read_text(), refnum), "cr"))
           .replace("{{toc}}", toc_html(toc, {})).replace("{{body}}", doc))
    BUILD.mkdir(exist_ok=True)
    HTML.write_text(out)
    uncited = set(refnum) - cited
    return toc, missing, uncited


def pandoc_inline(text):
    out = subprocess.run(PANDOC, input=text, text=True, capture_output=True, check=True).stdout.strip()
    return re.sub(r"^<p>|</p>$", "", out)


def roman(n):
    return ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"][n]


def toc_html(toc, pages):
    rows = []
    for entry in toc:
        level, target = entry[0], entry[-1]
        page = pages.get(target, "")
        if level == -1:
            rows.append(f'<p class="toc-part"><a href="#{target}">{html.escape(entry[1])}</a></p>')
        elif level == 0:
            rows.append(f'<p class="toc-front"><a href="#{target}"><span class="t">{html.escape(entry[1])}</span>'
                        f'<span class="dots"></span><span class="pg">{page}</span></a></p>')
        else:
            rows.append(f'<p class="toc-l{level}"><a href="#{target}"><span class="n">{entry[1]}</span>'
                        f'<span class="t">{html.escape(entry[2])}</span><span class="dots"></span>'
                        f'<span class="pg">{page}</span></a></p>')
    return "\n".join(rows)


# --------------------------------------------------------------------- PDF

def print_pdf():
    result = subprocess.run(["node", str(Path(__file__).parent / "print_pdf.js"),
                             str(HTML), str(PDF)], capture_output=True, text=True)
    if result.returncode:
        sys.exit(result.stdout + result.stderr)
    return json.loads(result.stdout.strip().splitlines()[-1])


def toc_pages(toc):
    """Read the page each contents entry points at from the printed PDF."""
    import pymupdf
    doc = pymupdf.open(PDF)
    wanted = {entry[-1] for entry in toc}
    pages = {}
    for page in doc:
        for link in page.get_links():
            name = link.get("nameddest")
            if name in wanted and name not in pages and "page" in link:
                pages[name] = link["page"] + 1
    return pages, len(doc)


def normalize_outline():
    """Restore heading text that Chromium joins or repeats at line breaks."""
    import pymupdf
    headings = [(int(level), " ".join(html.unescape(re.sub(r"<[^>]+>", "", title)).split()))
                for level, title in re.findall(r"<h([1-6])[^>]*>(.*?)</h\1>",
                                               HTML.read_text(), flags=re.S)]

    def compact(label):
        return "".join(label.split()).casefold()

    with pymupdf.open(PDF) as doc:
        outline = doc.get_toc(simple=False)
        if len(outline) != len(headings):
            raise ValueError("PDF outline length differs from the HTML heading count")
        for (level, title), (depth, label, _, target) in zip(headings, outline):
            if level != depth or compact(title) not in compact(label):
                raise ValueError(f"PDF bookmark {label!r} does not match heading {title!r}")
            if title != label:
                # Edit only Title, preserving destinations, structure and expansion.
                doc.xref_set_key(target["xref"], "Title", pymupdf.get_pdf_str(title))
        if doc.is_dirty:
            doc.saveIncr()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--html", action="store_true", help="write build/book.html and stop")
    ap.add_argument("--only", type=int, nargs="+", help="typeset only these chapters (draft)")
    ap.add_argument("--strict", action="store_true", help="fail on dangling references or layout overflow")
    args = ap.parse_args()
    if args.only:       # drafts never overwrite the published PDF
        global PDF, HTML
        tag = "-".join(f"{n:02}" for n in args.only)
        PDF, HTML = BUILD / f"draft-ch{tag}.pdf", BUILD / f"draft-ch{tag}.html"
    toc, missing, uncited = build_html(args.only)
    if uncited and not args.only:
        print("  sources never cited:", sorted(uncited))
    if args.html:
        return
    report = print_pdf()
    pages, _ = toc_pages(toc)
    text = HTML.read_text()
    start, end = text.index("<!--toc-->"), text.index("<!--/toc-->")
    HTML.write_text(text[:start] + "<!--toc-->" + toc_html(toc, pages) + text[end:])
    report = print_pdf()
    pages2, total = toc_pages(toc)
    assert pages == pages2, "contents page numbers moved between passes"
    normalize_outline()
    for item in report["overflow"]:
        print("  overflow:", item)
    print(f"Built {PDF.name}: {total} pages, {report['math']} formulas, {len(report['overflow'])} overflowing blocks")
    if args.strict and (missing or report["overflow"] or uncited):
        sys.exit("strict build failed")


if __name__ == "__main__":
    main()
