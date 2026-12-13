# Lab 29: Build a reviewer, then defeat it

Companion to Chapter 29, *Using Claude Science for Cancer Research*. Synthetic data only. No access to Claude Science or any network service is needed. Run the cells in order; later cells use names defined earlier.

An AI research workbench records every step an agent runs. A reviewer compares the claims in a report with that record. The first cell builds a small reviewer over an invented record, plan and report.

{{ example.py }}

Each finding corresponds to a kind of error that a record-based check can catch. The check was possible only because every claim pointed to the step that produced it.

## Investigate

Now give the reviewer an analysis that uses the wrong method and reports it faithfully: cells treated as independent when they come from a handful of donors, in a study with no true effect. Predict what the reviewer will say, and what the donor-level p-value will be.

{{ explore.py }}

Nothing is flagged, because nothing is inconsistent. Validity is a separate question from consistency, and answering it takes knowledge of the right method.

## Extended example: a provenance manifest

What is the least that must be recorded to tell whether two results share an origin?

{{ recipe_manifest.py }}

## Debrief

Consistency checks are cheap and worth automating. They catch transcription errors, invented numbers, skipped steps and misattributed citations. They do not catch errors of design, which is what most of this book is about. When you direct an agent, put the design decisions in the plan, put the controls in the method, and keep the record.

## Graduate problem

### Design effect by hand
A study has 10 patients per arm with 50 image patches per patient. The intraclass correlation of a patch-level feature is 0.4. Compute the design effect, the effective number of independent observations per arm, and the factor by which a patch-level standard error is too small. Then check the false-positive rate by simulation, adapting `study`.

{{ attempt }}

### Worked reasoning
Design effect = 1 + (50 - 1) x 0.4 = 20.6. Effective observations per arm = 500 / 20.6, about 24. The standard error is understated by the square root of 20.6, about 4.5. In `study`, an intraclass correlation of 0.4 with unit cell-level noise needs a donor standard deviation of sqrt(0.4 / 0.6), about 0.82.
