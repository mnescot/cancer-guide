# Lab 14: Inspect a contrastive objective

Companion to Chapter 14, *Multimodal Foundation Models*. Synthetic data only. Run the cells in order.

This lab opens up the objective that trains image-text models such as CLIP. You will compute the loss for a three-by-three batch by hand and in code, change the temperature, train a small projection that aligns two synthetic feature spaces, use aligned embeddings for zero-shot classification, and audit a retrieval benchmark that rewards the wrong cue. Nothing is downloaded; the encoders are simulated so that every number can be checked.

## Part 1: A similarity matrix and its loss

Three images and three reports have already been encoded as unit vectors in two dimensions. The product `image @ text.T` holds every pairwise cosine similarity: entry (i, j) compares image i with report j, and the diagonal holds the designated pairs. The function `contrast` divides the matrix by a temperature, and for each row computes the cross-entropy of picking the diagonal entry among all entries in the row. `loss` averages the image-to-text and text-to-image directions.

Before running the cell, look at the vectors. Which report is most similar to image 0? Is it report 0?

{{ example.py }}

The diagonal similarities are 0.8, 0.8 and 1.0, which sounds good. But rows 0 and 1 each have an off-diagonal entry of 1.0: image 0 is identical to report 1, and image 1 to report 0. The assertion records that the row-wise winners are reports 1, 0 and 2. Two of three retrievals are wrong, and the loss of 1.429 is higher than the 1.099 (log 3) that a model with no information would score. `np.logaddexp.reduce` computes the logarithm of the softmax denominator without exponentiating large numbers.

The objective assumes exactly one correct report per image. In a medical corpus many reports can describe the same visual pattern, so before trusting a loss or a retrieval score, inspect the alleged negatives.

## Part 2: Turn the temperature down

Lower the temperature tenfold. Does top-one retrieval change? Compare the loss with the original and explain the cost of confident mistakes.

{{ explore.py }}

The highest similarity in each row stays fixed, as the last assertion confirms: dividing a row by a positive number cannot change its order. But the loss rises from 1.43 to 13.33. A lower temperature concentrates probability on the top-ranked candidate, and here that candidate is wrong for two of the three rows.

## Part 3: Learn an alignment

Now train something. Two sets of 96 unit vectors are related by a hidden rotation plus noise; think of them as the outputs of a frozen image encoder and a frozen text encoder that have never seen each other. A single linear layer is trained with the symmetric contrastive loss on 64 pairs and evaluated on the 32 pairs it has not seen.

{{ recipe_contrast.py }}

All 32 withheld pairs are recovered at rank one. Keep the result in proportion: the relation is linear, the noise small and the candidate pool only 32. A larger pool or more noise makes nearest-neighbor retrieval harder. As a control, shuffle the training correspondences while preserving the test pairs; genuine alignment should fail when the cross-modal signal disappears.

## Part 4: Zero-shot classification

Once images and text share a space, a class can be described by a sentence. The next cell simulates aligned encoders for three lung tissue classes, classifies 300 images by their nearest prompt, and then shows two properties that matter in clinical use: the softmax "probability" depends on which prompts are on the list, and an unrelated image still receives a confident label.

{{ recipe_zeroshot.py }}

Adding a fourth prompt moves most of one image's probability to the new label although the image and the first three prompts are unchanged. More than half of the unrelated images receive a probability above 0.9 for some label, even though their best raw similarity is low. A softmax over candidates is a comparison among those candidates, not a calibrated probability of a diagnosis.

## Part 5: Audit the benchmark

The last cell does two things. First it computes the loss for one image whose similarities to three reports are 0.8, 0.8 and 0.6, when one or both of the first two reports are accepted as correct. Then it builds a retrieval benchmark from four hospitals and compares three models on two candidate pools: all 400 reports, and only the 100 reports from the query's own hospital.

{{ recipe_pools.py }}

The model that knows only the hospital scores about 1% on the full pool, four times chance, without recognizing a single case. Within a hospital it is at chance. Model A, whose embedding is dominated by the hospital signature, beats model B on the full pool and loses to it within sites. Report the random baseline next to every retrieval figure, and build candidate pools from hard negatives.

## Debrief

Temperature controls how sharply the loss responds to a similarity gap; it never changes the ranking. A contrastive probability is conditional on the candidate set. A retrieval score needs its pool size, its chance level and its definition of a correct match before it can be interpreted.

## Graduate problem

### A negative that deserves credit
For one image the similarities are 0.8, 0.8 and 0.6 with temperature 0.1. Two reports describe the same relevant finding. Compare the loss when only the first is labeled correct with the loss defined as minus the logarithm of the total probability on the two acceptable reports.

{{ attempt }}

### Worked reasoning
Subtract the maximum logit before exponentiation. The resulting weights are 1, 1 and exp(-2). The single-target loss is log(2 + exp(-2)), about 0.759. The set loss subtracts log(2), giving about 0.065. The alternative accepts either report. It no longer requires the model to distinguish which report belongs to this particular person.

### Evaluation exercise
Define one task where the set loss is defensible and one where it would reward an unacceptable identity error. Design a test that separates semantic retrieval from retrieval of an exact source record.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
