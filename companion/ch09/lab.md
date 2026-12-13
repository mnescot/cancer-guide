# Lab 9: Change the unit of inference

Companion to Chapter 9, *Single-Cell and Spatial Omics*. Synthetic data only. Run the cells in order. Nothing here needs Scanpy; the workflow is rebuilt from NumPy, SciPy and scikit-learn so that every step is visible.

A single-cell experiment measures thousands of cells from a handful of people. The first cell of this lab asks the simplest possible question about such data, "what fraction of cells are in a given state?", and shows that the answer depends on what you treat as the unit. Donor A contributed 100 cells, of which 90 are in the state; donors B and C contributed 10 cells each, with 2 and 0 in the state. The array `state` holds a fictional 0/1 label for each cell and `donor` records who it came from.

The pooled estimate treats every cell alike, so donor A supplies five-sixths of the evidence. The donor-weighted estimate first computes the fraction within each donor and then averages the three fractions, giving each person equal influence.

{{ example.py }}

The pooled fraction is 0.767 and the equal-donor fraction is 0.367. Both are correct answers to different questions: "what is a randomly chosen cell from this collection like?" and "what is a typical donor like?". Clinical claims are almost always about donors.

## Investigate

Duplicate every observation from A, as if that specimen had simply been sequenced more deeply. Which summary is invariant? Why would bootstrapping individual cells still understate uncertainty about a population of donors?

{{ explore.py }}

The pooled fraction moves from 0.767 to 0.827 although nothing about any donor changed; the equal-donor fraction stays at 0.367. A bootstrap that resamples cells keeps the same three donors in every replicate, so it measures how well these three people were measured and says nothing about how different a fourth person might be.

## Extended example: the workflow in miniature

Before any comparison between patients, single-cell data go through a standard sequence: quality control, normalization, selection of highly variable genes, principal component analysis, a nearest-neighbor graph, clustering and annotation. This cell simulates 1,800 cells of three types from six donors, including some damaged cells, and runs each step with plain array operations. Read the comments as section headings; Section 9.2 of the chapter explains each step and shows the equivalent Scanpy calls.

{{ recipe_workflow.py }}

About three-quarters of the count matrix is zero. Quality control removes every damaged cell, the variable-gene step recovers mostly marker genes without being told which they are, and the three clusters match the simulated cell types with no cluster dominated by one donor. Real data are never this clean, which is why each of those checks is worth printing.

## Extended example: cells are not replicates

Now the central experiment. Twelve donors, six treated and six not, contribute between 100 and 600 cells each. Every donor has their own expression level for every gene, as real people do. Treatment truly changes ten genes out of 200. The code tests each gene twice: once treating all cells as independent observations, and once after summing counts within each donor (pseudobulk) and comparing six donors with six.

{{ recipe_pseudobulk.py }}

Among the 190 genes that treatment does not affect, the cell-level test declares about three-quarters significant at p < 0.05; the pseudobulk test declares about one in twenty, as a valid test should. After Benjamini-Hochberg adjustment the cell-level analysis still reports well over a hundred false discoveries. Multiplicity correction cannot repair a p-value computed with the wrong unit.

## Extended example: Benjamini-Hochberg by hand

Four prespecified donor-level p-values are compared with the step-up cutoffs i × 0.05 / 4 and with SciPy's adjusted p-values.

{{ recipe_fdr.py }}

The largest rank whose p-value is under its cutoff is 2, so the first two hypotheses are rejected, and the adjusted p-values give the same decision.

## Extended example: a spatial null hypothesis

A synthetic tissue section has a tumor nest on the left, containing nearly all T cells and tumor cells, and stroma on the right. Cells are placed at random within each compartment, so T cells and tumor cells have no special attraction. The code counts graph edges joining a T cell to a tumor cell and compares the count with two permutation nulls: shuffling labels over the whole section, and shuffling only within each compartment.

{{ recipe_spatial.py }}

The whole-section shuffle reports strong "enrichment" of T-tumor contacts, which is nothing more than both cell types living in the nest. The within-compartment shuffle, which holds that fact fixed, finds nothing. The two p-values answer different questions; the analyst has to say which one is being asked.

## Debrief

Equal donor weighting is unchanged by deeper sampling of one specimen. A bootstrap over cells conditions on the same few donors and misses variation in which donors are sampled. The same idea runs through the whole lab: decide what the unit of replication is (donor, section, compartment), aggregate or permute at that level, and only then compute p-values and adjust them.

## Graduate problem

### Spend a measurement budget
Using donor variance 1 and cell variance 9, compare measuring 400 cells per donor in five donors with measuring 200 cells per donor in ten donors. Both options give 2,000 cells. How much precision is gained, and when might the first option still be necessary?

{{ attempt }}

### Worked reasoning
The variances are 1/5 + 9/2000 = 0.2045 and 1/10 + 9/2000 = 0.1045. The second standard error is about 71.5% of the first. For a rare class, however, 200 cells may seldom supply a usable profile. The design must also support the within-donor measurement. The calculation assumes equal cost per cell and ignores donor recruitment costs.

### Spatial exercise
Draw a graph consisting of two disconnected sections with unequal label counts. Enumerate the labels for a tiny example. Compare the distribution of unlike edges under pooled and section-specific permutations. State the biological question each calculation addresses.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
