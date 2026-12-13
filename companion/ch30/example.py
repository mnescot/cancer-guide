"""A synthetic search. Every page belongs to one frozen result set."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Page:
    run: str
    total: int
    start: int
    ids: tuple[str, ...]


def collect(pages):
    if not pages:
        raise ValueError("no response")
    run, total = pages[0].run, pages[0].total
    if not run or type(total) is not int or total < 0:
        raise ValueError("invalid search header")
    ids = []
    for page in pages:
        if (page.run, page.total) != (run, total):
            raise ValueError("search changed")
        if page.start != len(ids):
            raise ValueError("gap or overlap")
        ids.extend(page.ids)
    if not all(isinstance(i, str) and i.strip() for i in ids):
        raise ValueError("missing report ID")
    if len(set(ids)) != len(ids):
        raise ValueError("duplicate report ID")
    if len(ids) != total:
        raise ValueError("incomplete or excess results")
    return tuple(ids)


first = Page("demo-v1", 6, 0, ("R1", "R2", "R3"))
second = Page("demo-v1", 6, 3, ("R4", "R5", "R6"))
report_ids = collect([first, second])
print("reports", report_ids)
assert collect([Page("empty", 0, 0, ())]) == ()
