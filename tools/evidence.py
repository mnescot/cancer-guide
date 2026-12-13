"""Check reading numbers, links and review categories before typesetting."""
from collections import Counter
from pathlib import Path
import re
from urllib.parse import urlsplit

root = Path(__file__).resolve().parents[1]
categories = {"Paper", "Technical", "Author", "Related", "Pending", "Citation", "Web"}
unlinked = {"Pending", "Citation", "Web"}      # no pinned evidence link


def read_evidence(sources):
    entries = [s for s in (root / "REFERENCES.md").read_text().splitlines()
               if re.match(r"^\| \d+ \|", s)]
    assert len(entries) == len(sources)
    status = {}
    for i, (entry, (key, title, url)) in enumerate(zip(entries, sources), 1):
        number, tag, reading, grade, evidence, finding = entry.strip("| ").split(" | ")
        assert int(number) == i and key not in status, key
        assert tag == f'<a id="ref-{key.lower()}"></a>{key}', key
        assert reading == f"[{title}](https://{url})", key
        assert grade in categories and finding, key
        status[key] = grade
        links = re.findall(r"\[\d+\]\(([^)]+)\)", evidence)
        assert bool(links) == (grade not in unlinked), key
        for link in links:
            u = urlsplit(link)
            assert u.scheme == "https" and u.hostname == "github.com", key
            assert re.fullmatch(r"/[^/]+/[^/]+/blob/[^/]+/.+", u.path), key
            assert "/blob/main/" not in link and "/blob/master/" not in link, key
    return status


if __name__ == "__main__":
    sources = (root / "manuscript/sources.tsv").read_text().splitlines()
    statuses = read_evidence([row.split("|") for row in sources])
    print(len(statuses), "readings reconciled with review entries", Counter(statuses.values()))
