# Lab 24: Fail closed on an incomplete release

Companion to Chapter 24, *Azure for Governed Model Delivery*. Synthetic data only. Run the cells in order. Nothing in this lab contacts Azure, needs a subscription or reads credentials.

The chapter asks what evidence should be required before a model and its environment are promoted to the overnight release. The lab builds that evidence in three steps: a release gate that refuses anything incomplete, a toy access model that separates *denied* from *unreachable*, and an approval record bound to the exact artifacts it approves.

## Part 1: a gate that fails closed

A release record names a data asset, a schema version, an approval flag, a container image digest and a rollback target. The function `release` returns `True` only if every field is present and has exactly the expected form. Anything else, including a missing field or a value of the wrong type, gives `False`. A gate built this way *fails closed*: when in doubt it refuses.

Note the test `x.get("approved") is True`. The string `"true"` is truthy in Python, and a gate written as `if x["approved"]:` would accept it. Configuration files and web forms routinely turn Booleans into strings, so the distinction is not pedantry.

{{ example.py }}

The complete record passes. A record with the old schema version fails, and so does one whose approval is the string `"true"`.

## Investigate

Remove each required field in turn. Then substitute another syntactically valid image digest. What evidence is still missing from the gate?

{{ explore.py }}

Every omission fails, as it should. But a digest of sixty-four `b` characters passes just as well as the original. The gate checks that the value *looks like* a digest. It has no connection to a registry or an approval system, so it cannot know whether that digest is the one that was reviewed. Part 4 repairs this.

## Extended example: make the job boundary explicit

The mapping below follows the Azure Machine Learning v2 command job schema. The names stand for a curated data asset (`cohort:8`), a vetted environment (`scoring:4`) and a managed compute cluster. The input is mounted read-only, the output is uploaded, and the job runs as a managed identity. Nothing is submitted.

{{ recipe_job.py }}

The assertions tie the job to the release record of Part 1: the job's input must be the very asset the record names. The `${{inputs.data}}` placeholders are filled in by the service with the paths at which it mounts the data.

## Extended example: denied is not the same as unreachable

The next cell models access the way the chapter describes Azure's: roles are assigned to principals at a scope and apply to everything beneath it; a role that manages resources (`Contributor`) does not grant access to the data inside them; and a request must also have a network route. Scopes here are simplified to a storage account and its containers. The function `attempt` reports the *first* control that stops a request.

{{ recipe_access.py }}

Read the table of results as a test plan. The job identity can read the curated container and write attempts; it cannot read raw notes, overwrite its input or write the release. The developer, who can manage every resource in the subscription, cannot read the data. The last test is the instructive one: from a workstation the request never reaches the service, so its failure says nothing about authorization. The final lines add one broad role assignment at the account scope, and the raw notes become readable.

## Extended example: bind the approval to the artifact

Here each artifact is reduced to a digest of its bytes, and the approval is a statement listing those digests, the submitter, the approver and the rollback target, with a keyed signature (a stand-in for a real signing service). `promote` returns the list of reasons to refuse. The second half compares two releases on five boundary fixtures.

{{ recipe_promotion.py }}

The approved build is promoted. A rebuilt image, however small the change, has a different digest and is refused. An approval record edited after signing fails twice: the signature no longer matches, and the submitter is now the approver. In the fixture comparison the largest score difference is 0.00002, well inside a tolerance of 0.0001, yet the patient on the cutoff moves from one side of 0.5 to the other.

## Extended example: sizing the data path

The last cell reproduces the chapter's arithmetic for downloading a 24 GiB cohort, for reading 8% of it on demand, and for the disk a worker needs.

{{ recipe_data_path.py }}

## Optional: build the job with the Azure ML SDK

If `azure-ai-ml` is installed (it is not in `requirements.txt`), this cell constructs the same command job with the SDK and checks that it agrees with the mapping. It submits nothing and asks for no credential. Without the SDK it prints a message and moves on.

{{ recipe_sdk_check.py }}

## Debrief

All omissions fail. Another valid digest passes the first gate because that check does not tie approval to a particular build; the signed statement does. A denial is evidence of least privilege only if the same identity, over the same route, can perform a permitted control operation. And numerical closeness between two releases is not the same as identical decisions.

## Graduate problem

### How much disk space is enough?
Assume a training worker downloads 24 GiB, makes a second materialized representation occupying 18 GiB, writes 6 GiB of outputs and consumes 4 GiB for logs and package caches. All coexist. The team requires 20% of the disk to remain free. Find the minimum capacity.

{{ attempt }}

### Worked reasoning
Peak use is 52 GiB. If this is at most 80% of capacity, the disk must hold at least 52/0.8 = 65 GiB. Adding 20% to used space would give 62.4 GiB, leaving less than the required fraction free. Include measured peaks during retries and cleanup before choosing a real allocation.

### Architecture exercise
Draw the identity path for someone who may submit experiments but may never approve a release. Define a test showing that neither the submitting identity nor its compute identity can overwrite the approved output. Describe what records a reviewer would inspect.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
