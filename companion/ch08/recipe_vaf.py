# What a variant allele fraction can and cannot identify.
from math import sqrt

from scipy.stats import binom


def expected_vaf(purity, tumor_copies, altered_copies, clonal_fraction=1.0,
                 germline_copies=0):
    """Expected fraction of DNA copies at a locus that carry the variant.

    purity           fraction of cells in the specimen that are tumor cells
    tumor_copies     total copies of the locus in each tumor cell
    altered_copies   variant copies in each tumor cell that carries it
    clonal_fraction  fraction of tumor cells that carry the variant
    germline_copies  variant copies in each normal cell (0 somatic, 1 het)
    Normal cells are assumed to have two copies of the locus.
    """
    if not (0 <= purity <= 1 and 0 <= clonal_fraction <= 1):
        raise ValueError("purity and clonal_fraction must lie in [0, 1]")
    if not 0 <= altered_copies <= tumor_copies:
        raise ValueError("altered copies cannot exceed total copies")
    variant = (purity * clonal_fraction * altered_copies
               + (1 - purity) * germline_copies)
    total = purity * tumor_copies + (1 - purity) * 2
    return variant / total


# 1. Two different tumors, one observed fraction.
impure_clonal = expected_vaf(purity=0.6, tumor_copies=2, altered_copies=1)
pure_subclonal = expected_vaf(1.0, 2, 1, clonal_fraction=0.6)
print(f"impure clonal {impure_clonal:.2f}, pure subclonal {pure_subclonal:.2f}")
assert round(impure_clonal, 9) == round(pure_subclonal, 9) == 0.30

# 2. A fraction near one-half does not establish inheritance.
somatic = expected_vaf(1.0, 2, 1)                     # clonal, pure tumor
inherited = expected_vaf(0.6, 2, 1, germline_copies=1)
inherited_loh = expected_vaf(0.6, 2, 2, germline_copies=1)
print(f"somatic {somatic:.2f}, inherited {inherited:.2f}, "
      f"inherited with loss of the other allele {inherited_loh:.2f}")
assert somatic == inherited == 0.5 and round(inherited_loh, 9) == 0.8

# 3. Bounds on the clonal fraction when purity is known only as a range.
v, low_purity, high_purity = 0.25, 0.60, 0.80        # diploid, one copy
product = 2 * v                                      # purity x clonal fraction
bounds = (product / high_purity, product / low_purity)
print(f"clonal fraction between {bounds[0]:.3f} and {bounds[1]:.3f}")
assert [round(b, 3) for b in bounds] == [0.625, 0.833]

# 4. Precision: 12 supporting reads among 100, then correlated reads.
alt, depth, rho = 12, 100, 0.02
se_independent = sqrt(alt / depth * (1 - alt / depth) / depth)
design_effect = 1 + (depth - 1) * rho
se_correlated = se_independent * sqrt(design_effect)
print(f"standard error {se_independent:.4f} if reads are independent, "
      f"{se_correlated:.3f} with design effect {design_effect:.2f}")
assert round(se_independent, 4) == 0.0325 and round(se_correlated, 3) == 0.056

# 5. Depth decides what can be seen: chance of >= 3 supporting reads.
for depth in (100, 500, 2000):
    chance = [binom.sf(2, depth, vaf) for vaf in (0.10, 0.02, 0.005)]
    print(f"depth {depth:5}: " + "  ".join(f"{c:.3f}" for c in chance))
assert binom.sf(2, 100, 0.02) < 0.5 < binom.sf(2, 500, 0.02)
