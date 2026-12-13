# Lab 11: Geometry and metrics you can check

Companion to Chapter 11, *Radiology and Medical Imaging AI*. Synthetic data only. Run the cells in order.

A medical image is an array plus a rule that says where each element lies in the patient. This lab works with tiny synthetic arrays so that every number can be checked by hand. It has four parts: two shifted cubes that overlap equally but are not equally wrong, an index-to-millimeter transform with tests that can fail, three ways of scoring the same predictions, and a very small trained segmenter.

## Part 1: Two equal overlaps

The first cell builds a 4 x 4 x 4 cube inside an 8 x 8 x 8 volume. The voxels are not cubes: slices are 5 mm apart and the in-plane spacing is 0.7 mm. The function `shift` moves the mask by one voxel along one axis and returns two numbers: the Dice coefficient between the original and shifted masks, and the distance in millimeters between their centers of mass. Before running it, predict whether the two Dice values will differ.

{{ example.py }}

Both shifts keep three quarters of the cube, so both Dice values are 0.75. The physical displacement is 5 mm through the slices and 0.7 mm within a slice: equal overlaps hide a sevenfold difference. The cube stays away from the array edges, so `np.roll` wraps no foreground around to the other side.

## Investigate: isotropic voxels

Now set the spacing to 1 mm in every direction and run `shift` again. The assertion states what should happen.

{{ explore.py }}

Both displacements become one millimeter. On an isotropic grid, an index step is the same distance in every direction; on a clinical CT it usually is not. A centroid offset also misses shape errors that balance around the center, which is why Part 3 measures distance at the surface. Masks from two different scanners would in addition need a common physical reference and a validated registration before they could be compared at all.

## Part 2: An affine transform with independent tests

This cell implements the map from a voxel index (column, row, slice) to patient coordinates for the geometry of Worked example 11.2: column spacing 0.8 mm toward patient +y, row spacing 0.6 mm toward patient -x, slices 3 mm apart toward +z, first voxel at (10, 20, 30) mm. It then builds a deliberately wrong (transposed) matrix and shows that a round trip through the wrong matrix and its own inverse still returns the starting index. Only the four expected points, written down from the geometry and not produced by the code under test, expose the error. The last lines resample a label map two ways.

{{ recipe_geometry.py }}

The voxel at column 5, row 10, slice 2 lies at (4, 24, 36) mm. The transposed matrix puts it at (18, 17, 36) mm and passes its round trip regardless. Treating an index as a pixel corner instead of a center moves everything by 0.5 mm. Linear interpolation of the label map produces values between 1 and 3 that would round to a nonexistent organ 2; nearest-neighbor interpolation keeps the two real labels.

## Part 3: Three views of the same predictions

A reference mask holds two lesions of 900 and 100 pixels. Model A outlines the large lesion exactly and misses the small one. Model B outlines the small one exactly and 700 pixels of the large one. Model C is Model A plus a stray 16-pixel false mark. The cell scores each with pooled Dice, with lesion sensitivity and false marks under one-to-one matching of connected components (a lesion counts as found when at least half of it is covered), and finally revisits the cube of Part 1 with a Hausdorff distance in millimeters.

{{ recipe_metrics.py }}

Model A has the best Dice (0.947) and finds one lesion of two. Model B has the worst Dice (0.889) and finds both. Model C's Dice is within a point of A's, and it adds a mark the reader must dismiss. The surface distance separates the two cube shifts (5.0 mm and 0.7 mm) that Dice scored identically. Which model is "best" depends on whether the clinical question is total burden or whether a new lesion has appeared.

## Part 4: A minimal segmenter

The last cell trains two padded 3 x 3 convolutions to segment noisy discs. The tensors have batch, channel, height and width axes; the two convolutions preserve image size and together see a 5 x 5 neighborhood. Eighty images are used for training and sixteen are held out.

{{ recipe_phantom.py }}

The pooled test Dice is about 0.84. A logit above zero corresponds to a probability above 0.5, hence the threshold. This is a check of tensor handling and optimization on a simple shape, not a realistic model: there is no encoder, decoder or skip connection. Try smaller discs at evaluation. A change in size alone raises the fraction of boundary pixels and can lower Dice substantially with no change to the network.

## Debrief

Three habits follow from the lab. Keep the spacing and the index-to-patient transform with every array, and test the transform against points you can state independently. Report a distance in millimeters and a lesion-level count next to any overlap score. And decide before looking at results which of those numbers answers the clinical question.

## Graduate problem

### Which model missed more?
A scan contains two lesions of 900 and 100 voxels. Model A recovers the larger lesion exactly and misses the smaller. Model B recovers the smaller lesion exactly and 700 of the large lesion's voxels as a single component. Neither predicts extraneous voxels. Compute pooled Dice and lesion sensitivity for both at a reference coverage threshold of 50%.

{{ attempt }}

### Worked reasoning
A has pooled Dice 0.947 and lesion sensitivity 0.50. B has 800 true positive voxels, giving Dice 1,600/1,800 or 0.889, and lesion sensitivity 1.00. If the endpoint is total volume error, A misses 100 and B misses 200 voxels. The choice of primary measure determines which failure receives greater weight.

### Imaging exercise
Introduce a one-slice gap in a synthetic mask and compare connected-component counts before and after resampling. Report the physical gap in millimeters and explain why interpolation of a categorical mask can change the object count.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
