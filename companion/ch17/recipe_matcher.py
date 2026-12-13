"""Match one case against scoped evidence and keep the reason for every miss."""
import hashlib
import json
from dataclasses import asdict, dataclass

# Reviewed parent links in a fictional disease ontology, release "onto-3".
PARENT = {"H1a": "H1", "H1b": "H1", "H1": "SOLID", "H2": "SOLID"}


@dataclass(frozen=True)
class Assertion:
    key: str
    marker: str
    disease: str         # context in which the evidence was established
    drug_class: str
    direction: str       # "sensitivity" or "resistance"
    level: str           # the source's own category, kept verbatim
    begin: int           # valid from this knowledge-base period ...
    end: int             # ... up to, but not including, this one
    subtypes: bool       # reviewed policy: may it transfer to subtypes?


KB = [
    Assertion("A", "M1", "H2", "X", "sensitivity", "L1", 2, 6, False),
    Assertion("B", "M1", "H1", "X", "sensitivity", "L2", 2, 4, True),
    Assertion("C", "M1", "H1", "X", "sensitivity", "L1", 3, 6, True),
    Assertion("D", "M3", "H1", "X", "resistance", "R1", 3, 9, True),
    Assertion("E", "M1", "H1b", "Z", "sensitivity", "L3", 1, 9, False),
    Assertion("F", "M4", "SOLID", "Y", "sensitivity", "L1", 1, 9, True),
]


def lineage(disease):
    """The disease itself, then each broader concept above it."""
    while disease is not None:
        yield disease
        disease = PARENT.get(disease)


def in_scope(case_disease, a):
    """Exact context, or a broader one whose transfer policy was approved."""
    if a.disease == case_disease:
        return True
    return a.subtypes and a.disease in lineage(case_disease)


def match(case, kb):
    """Return (status, hits, excluded, not_tested) for one case."""
    needed = ("disease", "period", "tested", "found")
    missing = [f for f in needed if case.get(f) is None]
    if missing:
        return "unknown", [], {"context": "missing " + ", ".join(missing)}, []
    hits, excluded = [], {}
    not_tested = sorted({a.marker for a in kb} - set(case["tested"]))
    for a in kb:
        if a.marker not in case["found"]:
            continue                      # negative or not tested: see above
        if not in_scope(case["disease"], a):
            excluded[a.key] = f"disease context {a.disease}"
        elif not a.begin <= case["period"] < a.end:
            excluded[a.key] = f"valid only for periods [{a.begin}, {a.end})"
        else:
            hits.append(a)
    return ("match" if hits else "no match"), hits, excluded, not_tested


def snapshot(case, hits, release):
    """Freeze what was shown, with a fingerprint that detects later edits."""
    body = {"case": case, "release": release,
            "evidence": [asdict(a) for a in hits]}
    text = json.dumps(body, sort_keys=True)
    return dict(body, sha256=hashlib.sha256(text.encode()).hexdigest()[:12])


case = {"disease": "H1a", "period": 4, "tested": ["M1", "M2", "M3"],
        "found": ["M1", "M3"]}
status, hits, excluded, not_tested = match(case, KB)
print(status, [(a.key, a.direction, a.level) for a in hits])
print("excluded:", excluded)
print("not tested:", not_tested)
assert status == "match" and [a.key for a in hits] == ["C", "D"]
assert set(excluded) == {"A", "B", "E"} and not_tested == ["M4"]

# Three different answers that an interface must never merge.
assert match(dict(case, period=None), KB)[0] == "unknown"
assert match(dict(case, found=[]), KB)[0] == "no match"
assert match(dict(case, period=6), KB)[1] == [KB[3]]     # only D remains

packet = snapshot(case, hits, release="kb-2026.4/onto-3")
print("packet fingerprint:", packet["sha256"])
later = snapshot(dict(case, disease="H2"), hits, release="kb-2026.4/onto-3")
assert later["sha256"] != packet["sha256"]               # a correction shows
