# Lab 17: Refuse a near match

Companion to Chapter 17, *Precision Oncology and Clinical Decision Support*. Synthetic data only. Run the cells in order.

A molecular tumor board asks a narrow question: for *this* disease and *this* alteration, what evidence is current? A retrieval step that answers a slightly different question (the right marker in another disease, or a record that has since been withdrawn) produces a correct database lookup and a misleading clinical statement. This lab builds the smallest retrieval function that refuses such near matches.

The first cell defines one case and three evidence records with fictional codes. Each record is a tuple of a key, a disease, a marker and a validity period. Periods are half-open: a record with `begin = 2` and `end = 4` is valid in periods 2 and 3 and has expired by the start of period 4. Record A has the right marker in the wrong disease. Record B has expired. Record C satisfies every constraint. Before running the cell, predict what `retrieve` returns.

{{ example.py }}

The function returns `['C']`, a document identifier and nothing more. It has not decided that the evidence applies to the patient; it has found the one record a reviewer should read. Notice the two early `return None` lines. When the disease, the marker or the period is missing, the question cannot be evaluated, and the function says so instead of returning an empty list.

## Investigate

Compare an unknown marker with a known marker that has no records. Why should the interface distinguish these states?

{{ explore.py }}

A missing marker returns `None`: the context is unresolved and someone must find the report. A recognized marker with no records returns `[]`: the search ran and found nothing in scope. Each warrants a different next step, and a display that renders both as "no results" hides the difference.

## Extended example: a matcher that explains itself

The toy treats disease as an exact string. Real knowledge bases attach evidence to a disease concept in an ontology, give each assertion a direction (sensitivity or resistance) and an evidence level, and are released in versions. This recipe adds those qualifiers. It returns four things: a status (`unknown`, `no match` or `match`), the assertions in scope, the reason each near match was excluded, and the markers that the assay never tested. It then freezes the result as a packet with a fingerprint, so that a later correction is visible as a change.

{{ recipe_matcher.py }}

The case is disease H1a, a subtype of H1. Assertions C and D match because their H1 context carries a reviewed policy allowing transfer to subtypes; one predicts sensitivity and the other resistance, and both must be shown. A is excluded for its disease context, B because it expired, and E because it was established in a sibling subtype. Marker M4 has a tumor-agnostic assertion, but the assay did not cover it, so the honest answer for M4 is "not tested".

## Extended example: reliability and reliance

Two short calculations from the chapter. The first multiplies sequentially conditional stage success rates into an end-to-end figure and asks which stage is worth improving. The second classifies paired before-and-after answers from a reader study into helpful and harmful changes.

{{ recipe_reliance.py }}

## Debrief

Retrieval has three outcomes, not two: the question could not be asked, the question was asked and nothing matched, or something matched. A match identifies evidence to read; applicability to the patient remains a clinical judgment. Every exclusion has a recorded reason, and what was shown is frozen so that it can be reproduced after the underlying records change.

## Graduate problem

### A misleading agreement rate
In 100 simulated decisions, reviewers are correct before seeing a draft in 80. After seeing it, they correct twelve of the twenty mistakes and change eight previously correct answers to incorrect ones. Calculate final accuracy and the two conditional change rates. What additional evidence is needed to assess the value of the interface?

{{ attempt }}

### Worked reasoning
Final accuracy is (80 - 8 + 12)/100, or 84%. The correction rate among initial errors is 60%. The damage rate among initially correct answers is 10%. The net gain of four answers is insufficient to judge clinical consequences. Compare severity, time and performance after an unaided second look to isolate the draft's contribution.

### Design exercise
Sketch a review panel where a conflicting source and a superseded source are visually distinguishable. Define the action that invalidates the draft and how correction propagates to every copy already distributed.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
