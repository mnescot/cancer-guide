# Lab 26: Decide who receives weight

Companion to Chapter 26, *Privacy and Federated Learning*. Synthetic data only. Run the cells in order.

This lab has three parts. The first is pure arithmetic: it averages three site updates in two ways and shows that the choice of weights is a choice of target population. The second measures re-identification risk in a synthetic table and releases a noisy count. The third trains a small model by federated averaging and checks it against a pooled reference.

## Part 1: three updates, two averages

Each row of `updates` is a fictional change proposed by one hospital for a two-parameter model. The hospitals contributed 90, 9 and 1 patients. The function `average` combines the rows with whatever weights it is given. Weighting by `sizes` treats every *person* equally, which is what federated averaging does by default. Weighting by `np.ones(3)` treats every *center* equally.

Nothing here is private. The array exposes every site's update to whoever runs the cell, and the code implements neither secure aggregation nor differential privacy. It isolates one question: who receives weight?

{{ example.py }}

Both averages are computed correctly, and they point in opposite directions: the person-weighted first component is 0.099 and the center-weighted one is -0.2. The single patient at the third site has almost no influence on the first average and a third of the influence on the second. Neither is wrong. They answer questions about different populations, and a protocol has to say which one it intends.

## Investigate: a site drops out

Now remove the smallest center from the person-weighted calculation by giving it weight zero, as would happen if it failed to connect for a round. Before running the cell, predict how far the global update will move.

{{ explore.py }}

The global update moves by less than 0.02 in Euclidean norm, and the first component changes from 0.099 to 10.8/99, about 0.109. A monitor that watched only the size of the change would see nothing unusual. Yet one population has lost its entire representation in this round. A small numerical difference can hide the complete absence of a site.

## Part 2: re-identification risk and a noisy count

The next cell builds a synthetic table of 2,000 people with four quasi-identifiers (age, sex, a three-digit area code and year of diagnosis). It computes, for every person, how many people share their exact combination of values. The smallest such group size is the table's *k*. The cell then generalizes the columns (ten-year age bands, five-year periods, two-digit regions), suppresses the people who remain in groups smaller than five, and finally releases one count through the Laplace mechanism at two values of epsilon.

Read the output in two steps. First compare the fraction of unique people before and after generalization. Then compare the simulated standard deviation of the noise with the theoretical value $\sqrt{2}/\varepsilon$.

{{ recipe_privacy.py }}

With exact values almost everyone (97%) is unique. After generalization fewer than 1 in 1,000 is unique, and suppressing 43 records leaves a table in which every group has at least five members. The price is resolution: an analysis that needed exact age can no longer be run. The Laplace noise has standard deviation 1.41 at $\varepsilon = 1$ and 5.66 at $\varepsilon = 0.25$, so a count of 73 survives either setting, but a count of 3 would not survive the second.

## Part 3: federated averaging against a pooled reference

The last cell simulates three hospitals of 600, 300 and 100 patients that differ in case mix and in baseline risk. It trains a logistic regression by federated averaging with 1, 5 and 50 local gradient steps per round and compares each result with the model fitted to the pooled data. In a real federation the pooled data would not exist; the simulation builds it only as a reference. The assertion in the middle of the cell is the implementation test described in Section 26.5: with one local step, the federated round must equal a pooled gradient step to numerical precision.

{{ recipe_fedavg.py }}

With one local step per round the federated model converges to the pooled optimum (distance 0.000). With 5 and 50 local steps it settles at different parameters (distances 0.092 and 0.220) and a slightly higher pooled loss, because each site drifts toward its own optimum between communications. The final line removes the smallest site from every round. The pooled loss rises only from 0.5117 to 0.5207, but the loss on that site's own patients rises from 0.7011 to 0.8244: the federation's headline number barely moves while the absent hospital's patients are served much worse.

## Debrief

Three results are worth carrying away. Weights define the population a federated model is fitted to. Equality with central training holds for one synchronized gradient step and generally fails after several local steps on heterogeneous sites. And none of the arithmetic in Parts 1 and 3 provides any privacy guarantee: that requires the separate mechanisms of Sections 26.3, 26.4 and 26.7.

## Graduate problem

### Budget a repeated count
An approved teaching example releases four counts from the same people, each protected with pure privacy parameter 0.25. Assume unit sensitivity. Compute the scale and standard deviation of the independent Laplace noise for each release and the basic composition bound.

{{ attempt }}

### Worked reasoning
The scale is four. A Laplace variable with scale b has variance 2b², so the standard deviation is about 5.66. Basic composition gives a total epsilon at most one. A count of three can be overwhelmed by this level of noise. Relative error and disclosure risk must both inform whether the statistic should be released.

### Collaboration exercise
Create a threat model for a small participating center that can be absent for an entire training round. Distinguish protection of its update from protection of a single person's records. Describe the assumptions behind each guarantee.

**Your response**  
State your assumptions and identify one observation that would change your conclusion.
