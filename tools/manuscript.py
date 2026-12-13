"""Read the Markdown manuscript and check that it follows the house conventions.

The conventions are described in manuscript/STYLE.md. Run this file directly to
lint every chapter:  python tools/manuscript.py  [--write-listings]
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MS = ROOT / "manuscript"
CITE = re.compile(r"\[(@[A-Za-z0-9_]+(?:;\s*@[A-Za-z0-9_]+)*)\]")
REQUIRED = ["Learning objectives", "Summary", "Key terms", "Exercises",
            "Solutions to selected exercises", "Further reading"]
MAX_CODE_COLUMNS = 80


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def split_fences(text):
    """Split into [prose, fence, prose, ...]; odd items are fenced code blocks."""
    return re.split(r"(^```.*?^```[ \t]*$\n?)", text, flags=re.M | re.S)


def load_sources():
    rows = [line.split("|") for line in (MS / "sources.tsv").read_text().splitlines() if line]
    extra = MS / "sources.d"
    if extra.is_dir():
        seen = {r[0] for r in rows}
        for f in sorted(extra.glob("*.tsv")):
            for line in f.read_text().splitlines():
                if line and line.split("|")[0] not in seen:
                    rows.append(line.split("|"))
                    seen.add(line.split("|")[0])
    assert all(len(r) == 3 for r in rows), [r for r in rows if len(r) != 3]
    return rows


class Chapter:
    def __init__(self, path):
        self.path = path
        self.number = int(path.stem[2:])
        self.text = path.read_text()
        first, rest = self.text.split("\n", 1)
        assert first.startswith("# "), f"{path.name}: first line must be '# Title'"
        self.title = first[2:].strip()
        pieces = self._split(rest)
        self.preamble = pieces[0].strip()
        self.sections = [(pieces[i].strip(), pieces[i + 1].strip("\n")) for i in range(1, len(pieces), 2)]

    @staticmethod
    def _split(rest):
        """Split on level-two headings that are not inside code fences."""
        pieces, current, heading = [], [], None
        fenced = False
        for line in rest.split("\n"):
            if line.startswith("```"):
                fenced = not fenced
            if not fenced and line.startswith("## "):
                pieces.append("\n".join(current))
                pieces.append(line[3:])
                current = []
            else:
                current.append(line)
        pieces.append("\n".join(current))
        return pieces

    def has(self, title):
        return any(t == title for t, _ in self.sections)

    def section(self, title):
        return next(body for t, body in self.sections if t == title)

    @property
    def prose(self):
        return "".join(split_fences(self.text)[0::2])

    @property
    def citations(self):
        return {k.strip().lstrip("@") for m in CITE.finditer(self.prose) for k in m[1].split(";")}

    @property
    def key_terms(self):
        return re.findall(r"^- \*\*(.+?)\*\*[:.]? +(.+)$", self.section("Key terms"), flags=re.M)

    @property
    def words(self):
        return len(re.findall(r"\b[\w'’-]+\b", self.prose))

    def listings(self):
        """Yield (source path, code in the manuscript) for blocks tied to a companion file."""
        for m in re.finditer(r"^<!-- listing: (\S+?)(?:#L(\d+)-L(\d+))? -->\n```\w*\n(.*?)^```", self.text, flags=re.M | re.S):
            yield m[1], (int(m[2]), int(m[3])) if m[2] else None, m[4]

    def lint(self, sources):
        n, problems = self.number, []
        titles = [t for t, _ in self.sections]
        for title in REQUIRED:
            if title not in titles:
                problems.append(f"missing section '## {title}'")
        numbered = [t for t in titles if re.match(r"\d+\.\d+ ", t)]
        if [t.split()[0] for t in numbered] != [f"{n}.{i}" for i in range(1, len(numbered) + 1)]:
            problems.append(f"numbered sections out of sequence: {[t.split()[0] for t in numbered]}")
        for t in titles:
            if t not in REQUIRED and t not in numbered:
                problems.append(f"unexpected section '## {t}'")
        order = [t for t in titles if t in REQUIRED]
        if order != [t for t in REQUIRED if t in order]:
            problems.append("end-of-chapter sections are out of order")
        for kind in ("Figure", "Table", "Listing", "Worked example"):
            pattern = {"Figure": r"^!\[Figure (\d+)\.(\d+)[:.] ", "Table": r"^\*\*Table (\d+)\.(\d+)\*\*",
                       "Listing": r"^\*\*Listing (\d+)\.(\d+)\*\*", "Worked example": r"^> \*\*Worked example (\d+)\.(\d+)"}[kind]
            found = [(int(a), int(b)) for a, b in re.findall(pattern, self.prose, flags=re.M)]
            if found != [(n, i) for i in range(1, len(found) + 1)]:
                problems.append(f"{kind} numbers out of sequence: {found}")
        for m in re.finditer(r"^!\[.*?\]\(([^)\s]+)\)", self.prose, flags=re.M):
            if not m[0].startswith("![Figure "):
                problems.append(f"image without 'Figure N.M: caption': {m[0][:60]}")
            if not (MS / m[1]).is_file():
                problems.append(f"missing figure file {m[1]}")
        known = {s[0] for s in sources}
        for key in sorted(self.citations - known):
            problems.append(f"unknown citation key @{key}")
        if self.has("Exercises"):
            ex = re.findall(r"^\*\*(\d+\.\d+)\*\*", self.section("Exercises"), flags=re.M)
            if ex != [f"{n}.{i}" for i in range(1, len(ex) + 1)]:
                problems.append(f"exercise numbers out of sequence: {ex}")
            if self.has("Solutions to selected exercises"):
                sol = re.findall(r"^\*\*(\d+\.\d+)\*\*", self.section("Solutions to selected exercises"), flags=re.M)
                if not sol or set(sol) - set(ex):
                    problems.append(f"solutions do not match exercises: {sol}")
        if self.has("Key terms") and len(self.key_terms) < 5:
            problems.append("fewer than five key terms in '- **term**: definition' form")
        for i, fence in enumerate(split_fences(self.text)[1::2]):
            for line in fence.splitlines():
                if len(line) > MAX_CODE_COLUMNS:
                    problems.append(f"code line longer than {MAX_CODE_COLUMNS} columns: {line[:50]}...")
        for src, span, code in self.listings():
            f = ROOT / src
            if not f.is_file():
                problems.append(f"listing source {src} does not exist")
                continue
            lines = f.read_text().rstrip("\n").split("\n")
            want = "\n".join(lines[span[0] - 1:span[1]] if span else lines) + "\n"
            if code != want:
                problems.append(f"listing differs from {src}" + (f" lines {span[0]}-{span[1]}" if span else ""))
        return problems

    def write_listings(self):
        def repl(m):
            lines = (ROOT / m[1]).read_text().rstrip("\n").split("\n")
            code = "\n".join(lines[int(m[2]) - 1:int(m[3])] if m[2] else lines)
            return f"{m[0].split(chr(10), 2)[0]}\n{m[4]}\n{code}\n```"
        new = re.sub(r"^<!-- listing: (\S+?)(?:#L(\d+)-L(\d+))? -->\n(```\w*)\n.*?^```", repl, self.text, flags=re.M | re.S)
        if new != self.text:
            self.path.write_text(new)
            self.text = new


def load_chapters():
    return {c.number: c for c in (Chapter(p) for p in sorted(MS.glob("ch[0-9][0-9].md")))}


def main():
    sources = load_sources()
    chapters = load_chapters()
    only = [int(a) for a in sys.argv[1:] if a.isdigit()]
    failed = 0
    for n, ch in chapters.items():
        if only and n not in only:
            continue
        if "--write-listings" in sys.argv:
            ch.write_listings()
        problems = ch.lint(sources)
        failed += bool(problems)
        print(f"ch{n:02}  {ch.words:6,} words  {len(ch.sections):2} sections  " + ("OK" if not problems else "PROBLEMS"))
        for p in problems:
            print("      -", p)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
