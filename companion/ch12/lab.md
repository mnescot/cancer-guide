# Lab 12: Bags, weights and blind spots

Companion to Chapter 12, *Computational Pathology and Whole-Slide Images*. Synthetic data only. Run the cells in order.

A whole-slide image reaches a model as a *bag* of tile embeddings with one label for the whole slide. This lab uses no images: it works directly with small arrays of embeddings, so that you can check by hand what a pooling function does with them. It has four parts: the attention pool and its invariants, a gradient check, the arithmetic of sampling and coordinates, and a comparison of mean pooling with attention pooling on synthetic slides.

## Part 1: Test a bag invariant

The function `pool` takes a bag `h` (one row per tile) and one score per tile. It rejects an empty bag, a mismatched score vector and non-finite values, then turns the scores into weights with a softmax and returns the weighted sum of the rows together with the weights. Subtracting the maximum score before the exponential prevents overflow and leaves the weights unchanged. The two tiles are basis vectors, so the pooled coordinates happen to equal the weights.

{{ example.py }}

Scores of 0 and 1 give weights 0.269 and 0.731. The assertion confirms that the pool is invariant to permutation when scores travel with their tile vectors. The lab fixes the scores to isolate pooling behavior; a real attention module learns them jointly with a classifier.

## Investigate: duplicate a region

Repeat the lower-scoring tile four times. Can that region now dominate the pooled vector? Predict the weights before running the cell.

{{ explore.py }}

Four copies outweigh a single tile with score one because four exceeds exp(1): together they hold 0.595 of the weight. Densely or overlappingly tiled regions acquire extra mass with no change to the tissue or the encoder.

## Part 2: Differentiate the tile weights

For a squared loss between the pooled vector z and a target, the derivative with respect to tile score i is its weight times the inner product of (h_i - z) and (z - target). Raising one score redistributes weight over every tile, so the gradient has to account for the current pooled value. The cell computes this analytic gradient, checks it against a central finite difference that perturbs one score in each direction, and only then takes fifty gradient steps.

{{ recipe_attention.py }}

The loss falls from about 0.28 to below 0.0001. In a slide classifier the gradient would continue through the classification head into a score network shared by all bags. As a second check, verify that the components of the gradient sum to zero: adding a constant to every score leaves the pool unchanged.

## Part 3: Sampling, filtering and finding the tile again

Before any architecture matters, the informative tiles have to be in the bag and a reviewer has to be able to find them again. This cell computes the probability that 256 tiles drawn from 10,000 miss a 20-tile focus, the number of draws needed for a 5% miss rate, the effect of a tissue filter that discards six of ten positive tiles, the level-0 location of a field stored in the pixels of a downsampled level, and the size of an embedding cache.

{{ recipe_sampling.py }}

About six bags in ten carry a positive label without containing the focus. The filter halves storage and lowers the chance that the focus is sampled from 0.633 to 0.551. A field at (300, 200) on a level with downsample factor 4 starts at (1200, 800) in level-0 pixels, and a 256-pixel tile there spans 1,024 level-0 pixels.

## Part 4: Mean pooling against attention pooling

Finally, train two slide classifiers on 400 synthetic bags of 20 to 60 embeddings. Half the bags are positive and contain one to three "tumor" tiles whose embeddings are shifted along two dimensions. Both models see only the slide label. Because the simulation knows which tiles are tumor, we can also measure how much weight each model places on them. Padding positions are masked before the softmax.

{{ recipe_mil.py }}

Mean pooling gives tumor tiles their 5% share of the weight and reaches a test AUC of about 0.71. Attention pooling reaches about 0.92 and places about 83% of its weight on tumor tiles it was never told about. The simulation is kind to attention: every tile is in the bag, the signal lies along a clean direction, and nothing else correlates with the label.

## Debrief

Attention weights are relative to the bag, tile count acts as a vote, and a tile that is not sampled cannot be weighted. A model's slide-level accuracy therefore says little about where it looked. Localization needs its own evaluation against annotations made without sight of the model.

## Graduate problem

### A compute budget with a blind spot
A slide has 2,000 tiles, ten of which show a rare focus. A filter removes half the tiles but also six positive tiles. Under a with-replacement approximation compare the probability of observing at least one positive tile in 200 draws before and after filtering.

{{ attempt }}

### Worked reasoning
Before filtering the probability is 1 - (0.995)^200, about 0.633. After filtering four positive tiles remain among 1,000. The corresponding probability is 1 - (0.996)^200, about 0.551. Storage and processing fell, yet the focus is less likely to enter the bag.

### Pathology exercise
Design a blinded sample of discarded fields for review. Oversample low-confidence tissue calls, then specify the weights required to estimate the missed-focus fraction over the entire set of discarded fields.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
