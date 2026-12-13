# Lab 1: A first look at a cancer registry

Companion to Chapter 1, *Cancer for Computational Readers: Biology, Care and Data*. Synthetic data only. Run the cells in order.

This lab simulates a cancer registry in which the truth is known, and uses it to reproduce **stage migration**: stage-specific survival that improves when a more sensitive scanner is introduced, although no patient's outcome changes.

Each simulated patient has a true disease `burden` that no one observes. Survival to five years is drawn at random with a probability that falls as burden rises. The function `assign_stage` plays the part of the imaging department: it calls disease *metastatic* only when the burden exceeds what the scanner can detect. We stage the same patients with an old scanner (threshold 4.0) and a new one (threshold 3.0) and compare what a registry would report.

{{ example.py }}

Regional and metastatic survival both rise; overall survival is identical. The assertions at the end state this as facts the code must satisfy.

## Investigate

Who are the patients whose label changed, and how does their survival compare with the group they left and the group they joined? Predict the ordering before running the cell.

{{ explore.py }}

The movers are the sickest members of the regional group and the healthiest members of the metastatic group. Grouping patients by a quantity the scanner cannot change (here the true burden, which real data do not contain) removes the artefact.

## Extended example: endpoints from an event list

A patient's history is stored as dated events. Lines of therapy, progression-free survival and overall survival are all *derived* from that list by rules the analyst writes. Note how overall survival depends on the choice of starting point.

{{ recipe_journey.py }}

## Debrief

A recorded variable reflects both the patient's condition and the process that measured it. When the measuring process changes between eras, hospitals or patient groups, comparisons within a recorded category can mislead even though every individual record is correct. The same caution applies to derived endpoints: progression is dated by the scan that revealed it, and "survival" means nothing until its time zero is stated.

## Graduate problem

### Migration by hand
Eight patients: five recorded as regional with survival of 50, 45, 30, 22 and 18 months, and three recorded as metastatic with survival of 14, 9 and 7 months. Improved imaging reclassifies the two regional patients with the shortest survival as metastatic. Compute the mean survival in each stage before and after, and the overall mean.

{{ attempt }}

### Worked reasoning
Before: regional 165/5 = 33.0 months, metastatic 30/3 = 10.0 months, overall 195/8 = 24.4 months. After: regional 125/3 = 41.7 months, metastatic 70/5 = 14.0 months, overall still 24.4 months. Both stage-specific means rise by reclassification alone.

### Seminar question
A health system reports that five-year survival has improved in every stage of lung cancer over ten years. List the additional information you would request before accepting that care has improved, and describe one analysis that would be robust to changes in staging practice.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
