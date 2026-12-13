# Can the bag contain the focus, and can a reviewer find the tile again?
from math import ceil, comb, log


def miss_probability(eligible, positive, drawn):
    """Chance that `drawn` tiles sampled without replacement miss them all."""
    return comb(eligible - positive, drawn) / comb(eligible, drawn)


def draws_needed(eligible, positive, miss=0.05):
    """Draws with replacement that push the miss probability below `miss`."""
    return ceil(log(miss) / log(1 - positive / eligible))


exact = miss_probability(10_000, 20, 256)
approx = (1 - 20 / 10_000) ** 256
print(f"miss the focus: exact {exact:.3f}, approximation {approx:.3f}")
print("draws for a 5% miss rate:", draws_needed(10_000, 20))
assert round(approx, 3) == 0.599 and draws_needed(10_000, 20) == 1497

# A tissue filter that halves the tiles but discards six of ten positives.
before = 1 - (1 - 10 / 2_000) ** 200
after = 1 - (1 - 4 / 1_000) ** 200
print(f"focus enters the bag: before filter {before:.3f}, after {after:.3f}")
assert (round(before, 3), round(after, 3)) == (0.633, 0.551)


def to_level_zero(x, y, downsample, crop_origin=(0, 0)):
    """Top-left corner at a pyramid level -> level-0 pixel coordinates."""
    if downsample < 1 or min(x, y) < 0:
        raise ValueError("check coordinates and downsample")
    return (round(crop_origin[0] + x * downsample),
            round(crop_origin[1] + y * downsample))


# A field picked at (300, 200) on a level whose downsample factor is 4.
location = to_level_zero(300, 200, downsample=4)
footprint = 256 * 4                      # level-0 pixels spanned by 256
print("read_region location:", location, " level-0 footprint:", footprint)
assert location == (1200, 800) and footprint == 1024

# Size of an embedding cache: 1,024 float16 values per tile.
megabytes = 10_000 * 1_024 * 2 / 1e6
print(f"per slide {megabytes:.1f} MB; 5,000 slides {megabytes * 5:.0f} GB")
assert round(megabytes, 1) == 20.5 and round(megabytes * 5) == 102
