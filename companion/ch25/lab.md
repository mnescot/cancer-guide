# Lab 25: Rehearse a scan budget

Companion to Chapter 25, *Google Cloud for Cohort Analytics*. Synthetic data only. Run the cells in order. Nothing in this lab contacts Google Cloud, needs a project or reads credentials.

The chapter asks how a cohort query can give the same people tomorrow as today, at a cost known before it runs. The lab rehearses the pieces locally: a scan budget over date partitions, a parameterized dry-run request, a join that silently multiplies rows, an incremental refresh that survives a failed run, and a comparison of two exports that differ only in representation.

## Part 1: a scan budget over partitions

A table partitioned by day stores each day's rows separately, and a query that filters on the partitioning date reads only the matching days. The dictionary `parts` is a toy inventory: ten daily partitions of 4 GiB each. The function `estimate` adds up the partitions in the half-open interval from `start` (included) to `stop` (excluded) and raises an error if the total exceeds a cap, or if the interval or the cap is malformed.

{{ example.py }}

The interval from 2 January up to but not including 5 January covers three partitions, 12 GiB, exactly at the cap. This local inventory counts whole synthetic partitions. A real estimate comes from the warehouse's own dry run, which uses the actual schema, columns and query; this exercise makes no cost prediction for a live account.

## Investigate

Extend the stop date by one day, then try two adjacent half-open windows. Check both the budget rejection and the absence of double counting.

{{ explore.py }}

Four partitions exceed the cap and are refused. Two adjacent windows that share the boundary date 3 January add up to exactly the whole, because a half-open interval assigns the boundary to the second window only. Closed intervals would have counted that day twice.

## Extended example: dry-run a parameterized cohort

The body below is what the BigQuery REST method `jobs.insert` expects for a query job. The SQL contains named parameters `@start` and `@stop`; their values travel separately as typed `DATE` parameters, so no value is pasted into the SQL text. `dryRun` asks for validation and an estimate without execution, and `maximumBytesBilled` is a hard limit for a real run. No request is sent.

{{ recipe_query.py }}

The cap is serialized as a string, `"12884901888"`, because JSON numbers cannot be trusted to carry 64-bit integers exactly. The SQL counts visible rows in a window. It does not deduplicate clinical revisions; combine it with version selection (below) before reading a count as distinct observations.

## Extended example: the join that multiplies

Each of 12,000 synthetic episodes has four laboratory rows and three medication rows. The cell runs a naive query that joins both child tables to the episode table and then groups, and a sound query that aggregates each child table first. It then selects the current revision of each fact in a small versioned table, and finally fingerprints a cohort. SQLite stands in for the warehouse.

{{ recipe_cohort.py }}

The double join produces 144,000 rows. After grouping, both queries return 12,000 keys, but the naive one reports four times too many medication rows and three times the true laboratory total, while its mean laboratory value is correct. A result can pass a row-count check and a plausibility check on averages and still be wrong. The revision query keeps the corrected value of `f1`, drops the withdrawn `f2`, and keeps `f3`. The two fingerprints have the same count and different membership digests: ten people were exchanged for ten others.

## Extended example: a watermark and a failed run

An incremental refresh processes only what arrived since the last successful run, tracked by a *watermark*. The cell first shows why the increment must be selected by ingestion time and not by clinical release date, then replays the chapter's failed run.

{{ recipe_watermark.py }}

The retry processes the interval (100, 130] again because the watermark did not move, and the correction with sequence 131 is handled by the next run. Advancing the watermark before the release commits loses revisions 116 to 130 permanently.

## Extended example: one cohort, two serializations

Two systems export the same three records with different row order, different UTC offsets and different conventions for a missing code. The cell compares them as bytes and then as typed, canonical records.

{{ recipe_portable.py }}

The byte digests differ and the canonical records agree. The last lines show a trap: a timestamp whose local calendar date is 4 January falls after a cutoff of midnight UTC on 5 January.

## Optional: check the request against the BigQuery client library

If `google-cloud-bigquery` is installed (it is not in `requirements.txt`), this cell builds the same job configuration with the client library and confirms that it serializes to the same REST fields. It creates no client and sends nothing. Without the library it prints a message and moves on.

{{ recipe_sdk_check.py }}

## Debrief

Four partitions exceed the cap. The shared boundary belongs only to the second window. Actual bytes depend on query planning and projection. A bytes guard catches one class of error; it misses a poorly chosen join that is cheap to scan and wrong in its arithmetic, and it cannot tell whether the people in the cohort have changed.

## Graduate problem

### A correction during a failed run
The previous successful watermark is 100. A job starts with a committed high watermark of 130 and fails after emitting half its outputs. A correction arrives with sequence 131 before the retry. Define two valid recovery plans and one plan that can lose data.

{{ attempt }}

### Worked reasoning
A retry can process (100,130] again and handle 131 in the next run. Alternatively, create a fresh release covering (100,131] after establishing that 131 is committed. Both require idempotent acceptance of revisions and a single published manifest. Advancing to 130 before the failed run commits and retrying from there can permanently omit the unpublished half.

### Portability exercise
Create two serializations of the same synthetic cohort with different row order and timezone offsets. Write a comparison contract for the typed records. Explain which discrepancies could change the clinical cutoff even if the files show identical calendar dates.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
