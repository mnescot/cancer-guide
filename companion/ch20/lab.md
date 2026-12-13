# Lab 20: Eligibility logic and a confounded comparison

Companion to Chapter 20, *Clinical Trials and Causal Evidence*. All data are
synthetic and seeded, the code uses only the standard library and NumPy, and
nothing here is a real trial. Run the cells in order.

The lab has two parts. The first keeps an unresolved eligibility criterion from
becoming a wrongful exclusion by reasoning over three truth values. The second
corrects a confounded observational comparison by standardization and
inverse-probability weighting, and measures what that correction costs.

## Preserving an unknown

The toy expression requires criterion A and either B or C. All three variables
describe positive requirements after manual interpretation, and `None` means
unresolved evidence. In a conjunction one verified failure defeats the whole; in
a disjunction one verified pass suffices; and negation or a missing input leaves
an unknown as unknown. Python's ordinary truth testing treats `None` as false and
would silently lose that distinction, turning a missing lab value into a
wrongful exclusion.

{{ example.py }}

Enumerating all 27 states is a useful regression test when revising a parser.
Real criteria may require expert interpretation beyond this logic.

## Investigate

Replace every unknown with false. Count how many cases move from unresolved to
failed. What audit would show whether that policy disproportionately affects
referrals from particular routes?

{{ explore.py }}

Eleven unresolved combinations become failures. Collapsing unknown to false is a
policy choice with a measurable cost; audit source availability and exclusion
rates by referral route, with manual review of excluded records.

## The nested denominator of a matching pipeline

A matching system is a sequence of filters: retrieval, criterion review, and
reaching a coordinator in time. Each stage keeps a subset of what the previous
stage passed, so the fraction delivered on time is a product of nested
conditional rates, not a product of three unrelated accuracies. This recipe
computes both the per-stage pass rates and the end-to-end fraction.

{{ recipe_match.py }}

The fraction delivered on time is 0.56, which equals the nested product
`(40/50)*(35/40)*(28/35)` because the denominators telescope. An end-to-end yield
must be built this way, and each stage's denominator must count the cases it
wrongly dropped.

## Standardization, weighting and effective sample size

Two strategies, A and B, are compared across two risk strata. A was used mostly
in the lower-risk stratum and B in the higher-risk one, so the crude comparison
is confounded. This recipe computes the crude and standardized risks, the
inverse-probability weights, and the effective sample size of the weighted A
group.

{{ recipe_ipw.py }}

The crude comparison favors A (0.18 vs 0.33), but standardizing to a 50/50
population reverses it to favor B (0.30 vs 0.225): a Simpson's reversal driven by
confounding by indication. The weights that equalize the strata for A are 1.25
and 5, and the effective sample size of the 100 A recipients falls to 64. That
drop is the price of adjustment, and it is itself a number worth reporting.

## Graduate problem

### How many independent observations remain?
Use the A recipients in the standardization example. Calculate the approximate
effective sample size of the weighted group using the squared sum of weights
divided by the sum of squared weights. Interpret the difference from the original
head count.

{{ attempt }}

### Worked reasoning
The sum of weights is 200. The squared weights sum to 80 x 1.25^2 + 20 x 5^2 =
625. The effective sample size is 64, well below the 100 actual recipients.
Equalizing the covariate distribution gives a few observations considerable
influence. This diagnostic alone does not yield a valid causal standard error.

### Trial exercise
Change the target population to 80% higher-risk participants. Recalculate both
standardized risks. Explain why the absolute contrast changes and record which
assumptions are needed to transport the stratum-specific risks to this new
population.

**Your response**  
State your assumptions and identify one observation that would change your
conclusion.
