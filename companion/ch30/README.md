# Chapter 30 · Using Codex and the Life Science Research Plugin

[Read the chapter](../../manuscript/ch30.md) · [Open the notebook](lab.ipynb) · [Check the sources](../../REFERENCES.md#ref-lsplugin)

## Reproduce the calculation

Use the environment described in the [book README](../../README.md#run-a-lab). From the repository root, run the following commands. Both work offline using synthetic examples. Neither requires Codex, a plugin, credentials, or patient data.

```bash
python tools/run_chapter.py 30
python tools/check.py 30
```

Six fictional reports yield four eligible reports from three independent comparisons. Counting reports gives −2 percentage points. Counting trials gives +0.667 points with an approximate interval of −4.50 to +5.83. Changing R6 alone gives −0.333 points. These numbers are teaching examples.

## Try the review with Codex

Open this repository in an approved Codex workspace. Keep your copy free of private records, secrets, and restricted data. Select Life Science Research from the available plugins where supported. Send the following request before allowing any retrieval.

> Use Life Science Research to plan how to verify the two Basch articles cited in Chapter 21. Inspect only their public bibliography entries. List the candidate identifiers and the passages a reviewer would need to decide whether the randomization is shared. Show the intended queries without sending them. Then run the offline Chapter 30 lab with Codex and separate the statements you can verify locally from those that need the original articles.

Compare the response to the [claim ledger in Section 30.7](../../manuscript/ch30.md#307-hand-the-evidence-back-to-the-committee). Verify exact study identifiers, enrollment periods, participants, arms, and endpoints before accepting a link. An inaccessible service leaves the result unknown. The chapter gives optional public lookup templates. Nothing in the course requires submitting an external request.

## Optional offline client replay

This separate exercise uses the actual Python clients from [OpenAI's public plugin repository at the inspected revision](https://github.com/openai/plugins/tree/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/life-science-research). It is independent of the notebook. Use a trusted checkout of that revision under the applicable terms. Do not put a private plugin installation, keys, or live responses in this repository.

If you need a copy, these optional preparation commands fetch public source code from GitHub into a new sibling directory. Skip them when working entirely offline.

```bash
git clone --filter=blob:none --no-checkout https://github.com/openai/plugins.git ../oncology-plugin-source
git -C ../oncology-plugin-source sparse-checkout set plugins/life-science-research
git -C ../oncology-plugin-source checkout --detach 31d70cc1dabdeb08f4e12e9b2209de4d262e7f96
```

Run the replay with a local source path. Python's standard library is sufficient. Keep assertions enabled. The script checks SHA-256 digests of the three clients, then replaces the HTTP client with a test double and runs each response handler against local inputs. Different file revisions or line endings can cause the digest checks to stop the run. Inspect and review any changed implementation before treating its results as comparable.

```bash
python companion/ch30/replay_clients.py ../oncology-plugin-source/plugins/life-science-research/skills
```

Expected output

```text
Entrez preview 3, source total 6
Registry preview 3, source total 6, next token present
PMC XML parsed, no file supplied
```

The replay checks client behavior at a particular revision. It does not test upstream availability, search recall, the contents of any article, or the accuracy of a clinical conclusion.
