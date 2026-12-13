# Lab 23: Compute a work identity

Companion to Chapter 23, *AWS for Reproducible Oncology AI*. Synthetic data only. Run the cells in order. Nothing in this lab contacts a cloud service, needs an account or reads credentials.

The chapter's workload is an overnight batch: 12,000 synthetic study summaries must each receive one score or one documented rejection, and the results must be published as a single release. Cloud queues deliver notifications *at least once*, so the same request to do a piece of work can arrive two or three times. The lab builds, in miniature, the three devices that make repetition harmless: a work identity, a ledger with leases and fencing tokens, and a validated release.

## Part 1: a work identity

A unit of work is described by a small dictionary: which object (bucket, key and version), which preprocessing revision, and which model. The function `identity` serializes the dictionary in a canonical form (sorted keys, no optional whitespace) and hashes it with SHA-256. Two descriptions with the same content therefore get the same identity whatever order their fields were written in, and any change to any field gives a different one.

The loop then simulates three notifications: the job, an exact duplicate, and the same object at a new version. The dictionary `ledger` plays the part of a deduplication table. `setdefault` inserts a key only if it is absent, which is the single-process analogue of a conditional write.

{{ example.py }}

Two entries, not three: the duplicate notification found its identity already present and scheduled nothing. The new object version has a new identity, as it should, because different bytes may give a different score. The printed prefix is the first twelve hexadecimal characters of the digest. The digest identifies a description of work. It provides no secrecy and no authorization, and a real manifest would carry the full image digest and the store's actual version identifier.

## Investigate

Reverse the field order, then change only the preprocessing revision. Which of the two should consume another unit of compute?

{{ explore.py }}

Reordering fields changes nothing, because the canonical serialization sorts them. Changing the preprocessing revision from `r3` to `r4` creates new work: the same bytes pushed through different code are a different computation.

## Extended example: shape a batch request

A SageMaker Batch Transform job reads every object under an input prefix and writes results under an output prefix. If the output prefix is the same as, or nested inside, the input prefix, a later run can read an earlier run's predictions as if they were inputs. The function below builds the request mapping for the `CreateTransformJob` operation and refuses equal or nested prefixes. No cloud call is made; the names are placeholders.

{{ recipe_batch.py }}

The check is a string comparison under a naming convention. It cannot detect an object that was overwritten in place, which is why the chapter binds the work identity to a manifest of object versions and digests.

## Extended example: leases, fencing tokens and a validated release

A dictionary in one process cannot coordinate several workers. The class `Ledger` below imitates a table with conditional writes. `reserve` grants a lease with an expiry time and a token that increases at every takeover. `commit` succeeds only for the holder of the current token. Step 1 replays the chapter's two-worker scenario; step 2 delivers every shard notification one to three times in random order; step 3 assembles the release from committed results only and checks that every eligible episode has exactly one disposition.

{{ recipe_ledger.py }}

Read the output from the top. Worker A's late commit is rejected because its token is stale. Thirty-six deliveries cause exactly twenty launches. The release contains 11,876 scored and 124 rejected episodes, which together are the 12,000 eligible ones. The last line shows why the validator compares sets of keys and not totals: a list with one key missing and another repeated has the right length and is still rejected.

## Extended example: a deadline is a distribution

The release is complete only when the slowest shard has finished. This cell reproduces the chapter's capacity and reliability arithmetic and adds a small simulation of a dependency shared by all shards.

{{ recipe_deadline.py }}

With a 6% chance of a shared outage, even shards that are individually 99.9% reliable cannot deliver 95% of releases on time. Faster workers do not help; the shared dependency has to be addressed.

## Optional: validate the request shapes against the AWS SDK

If `boto3` is installed (it is not in `requirements.txt`), this cell checks the request mappings used in the chapter against the service definitions that ship with the SDK. It sends nothing and reads no credentials. Without the SDK it prints a message and moves on.

{{ recipe_sdk_check.py }}

## Debrief

A transform change creates a new identity; key order does not. An identity alone prevents duplicate *scheduling* in one process. Leases let a second worker take over from a dead one, fencing tokens stop the first worker from publishing if it was only slow, and a set-based validator stops a release that is the right size but has the wrong contents. Each device closes a gap left by the one before.

## Graduate problem

### What does the service promise?
Twenty independent shards must all finish on time with probability 0.95. Find the common per-shard completion probability required. Then assume a shared outage prevents any run from finishing with probability 0.06. Can faster workers alone meet the target?

{{ attempt }}

### Worked reasoning
The required per-shard probability is 0.95 raised to power 1/20, approximately 0.99744. Under the shared outage, even perfect conditional shard completion gives at most 0.94. Reducing processing time cannot remove an outage that prevents every run. Investigate the shared dependency or renegotiate the service requirement.

### Systems exercise
Draw a state machine for one shard and for the release manifest. Give each transition a precondition, actor and durable record. Simulate a retry after the pointer commit but before acknowledgment. Identify which operation must return the original successful result.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
