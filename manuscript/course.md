## A research record that survives a handoff
Begin the semester with one synthetic service. Choose the morning queue, a review of imaging discrepancies or a trial referral pathway. Post a one-page protocol naming the population, unit, decision time, comparator, allowed action, outcome, horizon and a specific circumstance that would halt further evaluation. Save this first version before running a model.

At the end of each course block, append a dated decision. Record what you learned, what changed and which earlier conclusion might no longer hold. Preserve unsuccessful runs that shaped the analysis. A model chosen after inspecting twenty variants should appear as the result of that search. Include the strongest discarded comparator and explain the rejection.

Midway through the semester, exchange research records with another team. The receiving team should reconstruct the denominator, reproduce the primary table and explain which source versions supplied one example score. It should then propose a plausible second interpretation of the reported effect. The originating team must either provide a discriminating test or weaken its claim.

The final submission contains the protocol history, an executable analysis with synthetic fixtures, one original figure with a table equivalent, a two-page decision memo and a short incident exercise. Include a contribution statement identifying which student can defend each result. Across the submission, the intended reader should be able to distinguish what was observed, what the model estimated and what would require intervention evidence.

An excellent report can conclude that the proposed model should be abandoned. Give a concrete alternative, such as improving referral linkage, and explain which measured limitation that change addresses.

## Journal club as a replication exercise
Choose one primary paper from the reading list. A clinical group might use the mammography study [MIRAI], an imaging group the pathology representation study [UNI], or an informatics group the trial matching study [TRIAL]. Read the methods and supplements before discussing the headline metric. Keep a record of details that cannot be recovered.

First reconstruct the study flow on one page. Count the independent people, measurements and institutions at each stage where the paper reports them. Mark every exclusion requiring information that might be unavailable at the proposed decision time. Determine whether pretraining, model selection and external evaluation draw on overlapping sources.

Next translate one reported claim into a statistic. Specify its numerator, denominator, direction, comparator and uncertainty unit. If the published data do not permit exact replication, construct the smallest synthetic example with the same logical structure. Demonstrate one way the statistic could change under a shift in selection or measurement. Clearly label the example as a methodological illustration.

Assign a second reader to defend the original design. Their task is to identify which criticism changes the claim under the authors' stated target, which concerns an alternative use case and which could be resolved by clarification. A fair critique distinguishes limited transportability from a flaw in internal validity.

End with a proposed replication that is meaningfully different from fitting a new model to the same public dataset. State what would be held fixed, what would vary and which finding would overturn the original interpretation. Use TRIPOD+AI [TRIPOD] for a prediction paper or an appropriate trial reporting guideline for an intervention study.

## The independent examination
A fictional network has two clinics and one central model. Each clinic contributes 1,000 episodes. At clinic A, 100 people have recorded events and 60 of them are selected among 200 reviews. At B, 40 have recorded events and 24 are selected among 200 reviews. Both teams celebrate equal event capture. A later audit discovers 40 additional events in B, eight among the selected episodes. No changes occur at A.

Calculate the initial and corrected capture and yield for each clinic. Determine whether any apparent equity conclusion changes. Identify what can and cannot be inferred about the review policy's effect. Propose an ascertainment study if outside events remain incompletely captured. Specify how the code would represent an event whose true date precedes its availability.

Now suppose the network pools the 400 slots across sites and uses the same probability threshold. Explain why the aggregate counts are insufficient to compute the new allocation. Describe the score-level data, calibration checks, transfer constraints and patient preferences needed before evaluating the change.

Finally, the overnight service publishes the revised results for A while B's correction is still processing. Draw a release protocol preventing a mixed snapshot, and specify what a clinician should see while the new run is incomplete. Explain how to test the protocol under a late correction and a worker retry.

Present a ten-minute defense. Each team member must answer a question outside their main discipline. A strong defense identifies a plausible explanation competing with its preferred one and gives a feasible way to distinguish them.

## Solutions and assessment criteria
A captures 60/100 events with yield 60/200, or 60% and 30%. B initially captures 24/40 with yield 24/200, or 60% and 12%. After reconciliation B captures 32/80 with yield 32/200, or 40% and 16%. Better ascertainment raises measured yield while reducing measured capture. Both numerator and denominator changed. Nothing in these counts identifies how many events outreach prevented.

An acceptable design samples both selected and unselected episodes for independent outcome ascertainment with known sampling probabilities. It retains clinical time, release time and actual system availability. Threshold reallocation requires person-level scores or sufficient distributions including ties and site. A valid release uses immutable site results, validation against one common cutoff and a single approved pointer switch. A prior snapshot must be distinguishable from current results.

Allocate 20 points to the target definition and defensible cohort, 20 to the statistical argument and uncertainty, 20 to the executable implementation and reproducibility, 15 to the clinical interpretation and assessment of unequal coverage, 15 to the design of a safe operating process and 10 to the oral defense. Score each dimension independently.

For full credit, each claim should be traceable to evidence, the analysis should survive reproduction and a meaningful failure case should alter the interpretation. Award partial credit for correct computation with an incomplete target or missing sensitivity analysis. A number supplied without a denominator, an unsupported claim of clinical benefit or a test result reconstructed from training data earns no credit for that particular claim. Ask for a corrected analysis before any proposed real-world use.
