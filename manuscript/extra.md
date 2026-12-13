02|A point-in-time join in SQL|recipe_sql.py
The classroom table represents one episode and one source. In a multi-site query, partition by site, stable source key and snapshot ID. Resolve revisable episode links afterward. Use bound parameters, validate unique revisions at ingestion and maintain an index on the episode key and release time. Retain the unfiltered provenance in a controlled table.
%%
An important test is equivalence across implementations. The notebook first reverses message order and then runs this SQL against an in-memory database. The added z record moves to hour nine in a correction released at seven. At eight, neither version is eligible. Filtering on event time first would restore the obsolete value. A production replay should also include duplicate source keys, timezone changes and access delays.
%%
Test two messages with the same release time. What should happen if both claim the same revision yet disagree about the value?
@@
10|Differentiate the tile weights|recipe_attention.py
For a squared loss on the pooled vector z, the derivative with respect to tile score i is its normalized weight times the inner product of (h_i - z) and (z - target). Increasing one logit redistributes weight over every tile. The gradient must therefore account for the current pooled value.
%%
A central finite difference perturbs one score in each direction. The program verifies the derivative before taking gradient steps. The toy target is a vector, making it possible to examine the geometry directly. In a slide classifier, gradients would pass through the classification head into a score function shared across all bags.
%%
Adding a constant to all logits leaves the pool unchanged. As a second check, verify that the components of the gradient sum to zero.
@@
11|Build a retrieval control|recipe_retrieve.py
A lexical baseline makes retrieval errors easy to inspect. Term frequency weights words within a document. Inverse document frequency discounts words common across the visible corpus. With L2-normalized rows, the sparse dot product computes cosine similarity. A custom token pattern retains the one-character code Z.
%%
Here the caller is assumed to have permission to request a particular record. A production service must derive that scope from an authenticated session and a policy check. Never make access rights depend on search ranking. The function rebuilds the index for a tiny corpus so the vocabulary cannot include future notes.
%%
Replace the query with a synonym absent from the text. An empty result can motivate semantic retrieval. Add a reviewed synonym set as a cheaper comparator before adopting a large encoder.
@@
21|Shape a batch request|recipe_batch.py
The following mapping illustrates arguments for the SageMaker CreateTransformJob operation. It assumes a SageMaker model whose container accepts one headerless CSV record per line and returns compatible line-oriented predictions. The names are placeholders. No cloud call is made.
%%
An S3 prefix selects objects whose membership can change. Before execution, materialize a closed, write-protected prefix from verified source versions. The lab checks nested prefixes under a restricted naming convention. Use a job name unique per attempt and reconcile each result with its input shard and record order.
%%
An actual job also needs reviewed execution permissions, key access, region-specific capacity, logging controls and a cleanup policy. Validate the payload against the installed SDK and test only with synthetic fixtures first.
@@
22|Make the job boundary explicit|recipe_job.py
This mapping illustrates an Azure ML v2 command job. The names stand for a curated data asset, a vetted environment and managed compute. The input is mounted read-only and output is uploaded. The template assumes a project scoring directory containing a reviewed score.py entry point.
%%
The code path is resolved relative to the job definition. Keep unrelated files and local secrets out of the upload directory. In the runtime contract, the scorer accepts a directory, verifies a manifest and writes an output directory containing predictions, counts and artifact identity. It must exit with failure on mismatched input.
%%
The example does not submit a job or create the referenced resources. Verify identity support on the target compute and test that the managed identity cannot write back to the input path.
@@
23|Dry-run a parameterized cohort|recipe_query.py
The BigQuery REST jobs.insert body below binds DATE parameters and asks for dry-run validation. Its fictional table partitions on release_date. The lab dates belong to a fixed synthetic inventory. No request is sent, and an actual job would also require a project, location and authorized principal.
%%
Inspect estimated bytes and the referenced tables in the dry-run response. Treat an unexpected table, absent estimate or validation error as a review condition. For an approved on-demand execution, retain the maximum bytes billed cap and bind the same parameters. An estimate may change as the underlying data changes.
%%
The SQL counts visible rows in a window. It does not deduplicate clinical revisions. Combine it with the version-selection logic from Chapter 2 before interpreting a count as distinct observations.
@@
26|Evaluate a constrained queue|explore.py
The flat vectors arrive sorted by day, with exactly twelve episodes per day. Reshaping is safe only under that contract. In production, group explicitly by service date, handle days with fewer eligible people and preserve a stable tie breaker.
%%
At three slots the model covers 91 of 181 events, compared with 62 for the baseline. Of 180 selected episodes, 91 have an event. That is a yield of 50.6%. The paired mean gain is 0.483 events covered per morning. The central 95% bootstrap interval is 0.283 to 0.683 under the stated assumptions.
%%
The estimate is conditional on one fitted model, one synthetic population and one data generator. It provides no clinical performance claim.
@@
26|Inspect the cases outside the queue|recipe_audit.py
Consider two ways to count coverage. Of 239 episodes missing a symptom score, 68 were selected and 21 of 56 events were covered. Among 481 with measured scores, 112 were selected and 70 of 125 events were covered. The missing group received a larger share of reviews per person but had lower event capture.
%%
Mean predicted risk is 17.7% against 25.1% observed. The Brier score of 0.154 improves on the training-prevalence baseline of 0.194, yet average risk is underestimated. A model can rank well and still mislead a reader who treats its probabilities literally.
%%
Keep this experiment retrospective. The next step is a prespecified evaluation of data completeness, recalibration on a new development period and independent validation. A prospective comparison would still be needed to estimate patient benefit.
@@
03|Train a neural baseline|recipe_torch.py
Start a fresh experiment with one row per person. The label depends on whether two features have the same sign. A single linear decision boundary cannot separate the four quadrants. A hidden layer with rectified linear units can approximate the interaction.
%%
The network emits a logit per person. Removing only the final dimension preserves the batch axis even for a one-person batch. The loss combines sigmoid and cross-entropy in one numerically stable operation. Convert to probabilities only at evaluation.
%%
Try a linear layer alone. Compare its accuracy with the nonlinear network on development folds before looking at a new holdout.
@@
04|Repair a distorted risk scale|recipe_calibrate.py
Simulate a score with exaggerated spread and a shifted intercept. Learn a logistic map on 800 observations. Preserve the other 800 for evaluation. In practice these two sets must also be independent of the base model's training data.
%%
The ROC area rounds to 0.736 both times. The Brier score changes from 0.232 to 0.156. With a positive fitted slope the calibration map is monotone, so every pair of distinct scores retains its ordering. A service choosing a fixed number of records to review would select the same people.
%%
A service using a fixed probability cutoff may receive a very different workload. Count predictions above 0.20 before and after calibration.
@@
08|Stack two molecular views|recipe_stack.py
Generate two synthetic matrices with one row per donor. Each contains an independent piece of the label signal. The stack sees only out-of-fold probabilities from the first 200 donors. The last 100 donors appear only in the final evaluation.
%%
The two ROC areas are 0.732 and 0.773. Combining predictions gives 0.835 in this simulation. The result depends on complementary signals and complete views by construction. More correlated views can offer much less.
%%
If donors contribute multiple rows, replace ordinary cross-validation with grouped folds and keep the entire donor outside each fitted component.
@@
09|Fit masks on a synthetic phantom|recipe_phantom.py
Generate noisy circles on a fixed grid. The tensors have batch, channel, height and width axes. Two padded convolutions preserve output size. Their combined receptive field spans five pixels along each axis.
%%
The test Dice is approximately 0.84 after pooling 16 synthetic masks. A logit above zero corresponds to probability above 0.5. This experiment checks tensor handling and optimization on a simple shape.
%%
Try smaller circles at evaluation. A shift in size alone changes the fraction of boundary pixels and can alter Dice substantially.
@@
12|Learn a cross-modal projection|recipe_contrast.py
Generate unit vectors in two coordinate systems related by a hidden rotation and noise. Train a linear projection using a symmetric contrastive loss. Only 64 pairs contribute gradients.
%%
All 32 withheld pairs are recovered at rank one in this deliberately simple example. The last batch supplies its own candidate pool. A larger pool or more noise makes nearest-neighbor retrieval harder.
%%
Shuffle the training correspondences while preserving the test pairs. Genuine alignment should fail when the cross-modal signal disappears.
@@
05|Check a competing-risk score|recipe_brier.py
Use the lab estimator. This example rejects censoring exactly at the horizon and requires positive censoring support.
%%
Run contributions(rows, 3, .2) and divide the sum by five. The notebook checks the result against 0.34.
%%
Try a risk of 0.5. Why does a competing death still contribute?
