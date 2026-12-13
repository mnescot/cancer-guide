# Lab 8: Restore the denominator

Companion to Chapter 8, *Cancer Genomics: Tumor Genomes and Inherited Risk*. Synthetic data only. Run the cells in order.

A sequencing assay can report on a gene only if it was designed to cover that gene and the specimen yielded enough usable reads there. This lab works with the smallest possible example of that fact. The array `calls` has one row per specimen and one column per anonymous genomic feature. An entry of 1 means an alteration was reported, 0 means the position was measured and nothing was found, and `NaN` means the feature was not measured in that specimen. The first two specimens were sequenced on an older panel that did not include the second feature.

The code computes the alteration rate for each feature in two ways. The first, `rate`, divides the number of positive calls by the number of specimens in which the feature was measured. The second, `naive`, replaces every `NaN` with 0 and divides by all four specimens, which is what happens silently when a wide table of calls is filled with zeros.

{{ example.py }}

Both features have the same observed rate, 0.5, among the specimens that could be evaluated. The naive rate for the second feature is 0.25: half the true denominator was never tested, and the zero-filled table counted those specimens as negative. Neither figure is the prevalence in all four specimens, because the two untested specimens could be anything.

## Investigate

Bound the fraction of all four specimens that carry the second feature by assuming first that every unmeasured value is 0 and then that every unmeasured value is 1. How informative is the observed fraction without further assumptions?

{{ explore.py }}

One of four specimens is known to be positive and two are unobserved, so the fraction for the second feature lies between 25% and 75%. The first feature, measured in everyone, has bounds that coincide at 50%. These are *identification bounds*: they describe what the data can say before any sampling uncertainty is added, and only an assumption about why specimens went untested can narrow them.

## Extended example: what an allele fraction identifies

A variant allele fraction is the share of sequencing reads at a position that carry the variant. The function `expected_vaf` implements the idealized mixing model of Section 8.3: tumor cells and normal cells contribute DNA copies in proportion to their number and their copy number. The cell then works through five small calculations: two different tumors that give the same fraction, an inherited variant that looks like a somatic one, bounds on the clonal fraction when purity is uncertain, the standard error of an observed fraction with and without correlated reads, and the chance of seeing at least three supporting reads at several depths.

{{ recipe_vaf.py }}

Read the output line by line. A fraction of 0.30 fits a clonal variant in a specimen that is 60% tumor and equally a variant in 60% of the cells of a pure tumor. A fraction of 0.50 fits a somatic variant in a pure tumor and an inherited heterozygous variant at any purity. The last table shows why assays aimed at low fractions need depth: at 100 reads a 2% variant yields three supporting reads only about a third of the time.

## Extended example: a coverage-only control

Two panel versions were used in different years, and a new treatment arrived with the new panel. The simulation gives genes 20 to 39 no effect on outcome at all. A model trained on a zero-filled matrix nevertheless appears to predict response, because "any call in genes 20 to 39" reveals which panel, and therefore which era, a specimen came from. The control is a model that sees only the number of covered genes.

{{ recipe_coverage.py }}

Compare the first two lines of output: coverage alone reaches nearly the same AUC as the full zero-filled matrix. Then compare the last two lines with the first: scored within one era, where coverage is constant, the same predictions discriminate far less. What remains is the real, modest signal from gene 0.

## Extended example: signatures need mutations

Signature fitting expresses a tumor's catalog of mutations as a non-negative mixture of known patterns. The toy below uses six mutation classes and three invented signatures. It fits one tumor with 5,000 mutations and one with 40, and shows how much fitted exposures vary across repeated tumors of each size.

{{ recipe_signatures.py }}

With thousands of mutations the fitted exposures sit close to the truth. With 40, a number typical of a targeted panel, the same tumor biology can return almost any answer for the smaller components.

## Debrief

The four cells make one argument from different directions. What a genomic assay did not measure is information of a different kind from what it measured and found absent, and a number such as an allele fraction or an exposure carries assumptions and sampling error that the report rarely prints. Keep the callable mask, the denominator and the measurement model alongside every feature you derive.

## Graduate problem

### An ambiguity that more precision cannot fix
A synthetic report gives v = 0.25. Assume diploid tumor and background cells, one altered copy in each carrying tumor cell and no altered background copies. Find two compatible pairs of p and f. If an independent estimate restricts p to 0.60 through 0.80, bound f.

{{ attempt }}

### Worked reasoning
The denominator is two, hence pf = 0.50. The pairs (0.50, 1.00) and (1.00, 0.50) both work. With the narrower range for p, f lies between 0.50/0.80 and 0.50/0.60, or 0.625 to about 0.833. These are conditional bounds under an idealized model. Increasing the precision of v cannot resolve the original ambiguity.

### Research exercise
Write a validation plan for two panel eras with partially overlapping coverage. Define a common-feature analysis, a coverage-only control and an evaluation for people excluded from the common-feature analysis. Explain which population each result describes.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
