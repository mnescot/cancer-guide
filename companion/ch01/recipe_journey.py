# One patient's record as dated events, and the endpoints derived from it.
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Event:
    day: date
    kind: str     # diagnosis, staging, biomarker, treatment, imaging, death
    detail: str


journey = [
    Event(date(2024, 3, 4), "diagnosis", "biopsy: adenocarcinoma of the colon"),
    Event(date(2024, 3, 11), "staging", "CT: liver lesions; clinical stage IV"),
    Event(date(2024, 3, 20), "biomarker", "KRAS wild-type; MSI stable"),
    Event(date(2024, 4, 2), "treatment", "start line 1: chemotherapy doublet"),
    Event(date(2024, 6, 25), "imaging", "partial response"),
    Event(date(2024, 12, 10), "imaging", "progressive disease"),
    Event(date(2025, 1, 7), "treatment", "start line 2: different regimen"),
    Event(date(2025, 5, 20), "imaging", "progressive disease"),
    Event(date(2025, 9, 14), "death", "any cause"),
]


def first(kind, after=None, contains=""):
    """Date of the first event of a kind, optionally after a date."""
    for e in journey:
        if e.kind == kind and contains in e.detail and (
                after is None or e.day > after):
            return e.day
    return None


def months(start, end):
    return round((end - start).days / 30.4375, 1)


diagnosis = first("diagnosis")
line1 = first("treatment", contains="line 1")
progression = first("imaging", after=line1, contains="progressive")
death = first("death")
lines = sum(e.kind == "treatment" for e in journey)

print("lines of therapy:", lines)
print("days from diagnosis to treatment:", (line1 - diagnosis).days)
print("progression-free survival from start of line 1:",
      months(line1, progression), "months")
print("overall survival from diagnosis:", months(diagnosis, death), "months")
print("overall survival from start of line 1:", months(line1, death), "months")
# The same patient has two different 'survival times': time zero is a choice.
assert months(diagnosis, death) > months(line1, death)
assert (lines, (line1 - diagnosis).days) == (2, 29)
