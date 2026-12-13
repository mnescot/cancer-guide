# Lab 15: Ranking a shortlist, and representing molecules honestly

Companion to Chapter 15, *AI for Drug Discovery*. All data are synthetic and
seeded, and nothing here needs a cheminformatics toolkit. Run the cells in order.

A drug program spends a scarce supply of experiments, so the question that runs
through this lab is how to rank what to test next without fooling ourselves: how
a diversity rule changes a shortlist, how a molecule is encoded so that a model
sees chemistry rather than spelling, and why a random train/test split flatters a
molecular model.

## Diversity at the review boundary

The rows below stand for candidate hypotheses in a fully reviewed archive. Each
has a chemical family, a model score and a label recording whether independent
evidence supported it. A reviewer can look at only the top three. `shortlist`
returns the top three either greedily by score or under a one-per-family rule
that trades raw score for breadth. A diversity constraint changes both the count
of supported hypotheses and the number of families represented; which matters
depends on the purpose of the review, and a diversity rule downstream can never
repair a contaminated split upstream.

{{ example.py }}

The unconstrained shortlist takes three candidates from family X and captures
three supported hypotheses; the diverse shortlist takes one each from X, Y and Z
and captures two.

## Investigate

Enrichment at three is the supported fraction of the shortlist divided by the
archive's background supported fraction of `4/6`. Compute it under both policies
and ask whether you would want the same ranking for a review of novel families
and a review of one established family.

{{ explore.py }}

Enrichment is 1.5 for the unconstrained list and 1.0 with the diversity rule. The
second list represents three families instead of one. Neither number is "better"
on its own; the right choice follows from the decision the review serves.

## Molecules as graphs and fingerprints

This recipe implements the representations of Section 15.3 on three tiny
molecules, with no external library. It builds a circular fingerprint by hashing
each atom's growing neighborhood, computes Tanimoto similarity from both the
feature sets and the bit counts, and runs one step of message passing. The
assertions are the lesson: renumbering ethanol's atoms leaves both the
fingerprint and the readout unchanged, and the hand example reproduces the 0.556
of the chapter.

{{ recipe_graph.py }}

Ethanol and propanol share more local structure (Tanimoto 0.33) than ethanol and
acetic acid (0.11), as chemistry would suggest.

## Random versus scaffold splits

The last recipe reproduces the chapter's central warning. It generates synthetic
fingerprints in scaffold families, where family membership and three
pharmacophore bits drive activity, then trains one random forest under a random
split and under a scaffold-grouped split, reporting the pooled AUC and the mean
nearest-training Tanimoto similarity for each.

{{ recipe_split.py }}

The random split reports an AUC near 0.83, the scaffold split near 0.64. The
second column of numbers explains the first: under the random split each test
molecule has a close training twin (similarity near 0.69), so the model only has
to interpolate; under the scaffold split the twins are gone (similarity near
0.27) and the model must generalize to new chemistry.

## Graduate problem

### Can two shortlists be ordered?
List A contains 12 supported, three unsupported and five unreviewed entries. List
B contains ten supported, nine unsupported and one unreviewed entry. Both have
length twenty. Can uncertainty about the unreviewed entries alone reverse the
ranking by precision?

{{ attempt }}

### Worked reasoning
A ranges from 0.60 to 0.85. B ranges from 0.50 to 0.55. Even the minimum for A
exceeds the maximum for B. This establishes ordering for these lists conditional
on the correctness and comparability of recorded assessments. It does not supply
a sampling interval for future lists drawn from a different evidence base.

### Research exercise
Design a temporal benchmark with records that have both publication and indexing
dates. Explain which dates define eligibility, when outcome follow-up ends and
how you will distinguish an unobserved assessment from evidence against a
hypothesis.

**Your response**  
State your assumptions and identify one observation that would change your
conclusion.
