# Check a report's claims against the record of what actually ran.
# The record and report are invented; the logic is that of a reviewer.

# Execution record: every step that ran, with the values it produced.
record = [
    {"step": "load", "code": "read counts.csv",
     "out": {"n_donors": 12, "n_cells": 2400}},
    {"step": "qc", "code": "drop cells with < 200 genes",
     "out": {"n_cells_kept": 2212}},
    {"step": "test", "code": "t-test per cell, treated vs control",
     "out": {"p_value": 0.0004, "mean_diff": 0.31}},
]
plan = ["load", "qc", "normalize", "test"]       # what was approved

# The report: each claim names the step and key it rests on, if any.
report = [
    {"text": "We analyzed 2,212 cells from 12 donors.",
     "value": 2212, "source": ("qc", "n_cells_kept")},
    {"text": "Expression was higher in treated cells (p = 0.0001).",
     "value": 0.0001, "source": ("test", "p_value")},
    {"text": "The effect replicated in a second cohort (AUC 0.91).",
     "value": 0.91, "source": None},
    {"text": "This agrees with a published atlas.",
     "doi": "10.1000/atlas.2021", "cited_title": "A lung cell atlas"},
]
# What each DOI actually resolves to (a lookup a connector would do).
resolver = {"10.1000/atlas.2021": "Soil microbial diversity in tundra"}


def review(record, plan, report, resolver):
    """Return findings; an empty list means nothing was flagged."""
    ran = {s["step"]: s["out"] for s in record}
    findings = []
    for step in plan:
        if step not in ran:
            findings.append(f"plan step '{step}' was approved but never ran")
    for claim in report:
        if "doi" in claim:
            actual = resolver.get(claim["doi"])
            if actual != claim["cited_title"]:
                findings.append(f"citation {claim['doi']} resolves to "
                                f"'{actual}'")
            continue
        if claim["source"] is None:
            findings.append(f"untraceable number {claim['value']}: "
                            "no step produced it")
            continue
        step, key = claim["source"]
        logged = ran.get(step, {}).get(key)
        if logged != claim["value"]:
            findings.append(f"report says {claim['value']}, "
                            f"record says {logged} ({step}.{key})")
    return findings


findings = review(record, plan, report, resolver)
for f in findings:
    print("-", f)
assert len(findings) == 4
# The first claim matched its source and raised nothing.
assert not any("2212" in f for f in findings)
