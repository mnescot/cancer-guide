# Deadline arithmetic for a release that needs every shard.
import numpy as np

# Capacity lower bound: 90 minutes, less 15 staging and 10 validation.
window = (90 - 15 - 10) * 60                 # seconds left for scoring
workers = 12_000 / (2 * window)              # 2 summaries/s per worker
print(f"scoring window {window} s, at least {workers:.2f} workers")
assert window == 3_900 and round(workers, 2) == 1.54


def all_on_time(per_shard, shards):
    """Probability that every one of `shards` independent shards is on time."""
    return per_shard ** shards


print(f"20 shards at 99%: {all_on_time(.99, 20):.3f}")
print(f"100 shards at 99%: {all_on_time(.99, 100):.3f}, "
      f"at 99.9%: {all_on_time(.999, 100):.3f}")
needed = .95 ** (1 / 20)
print(f"per-shard reliability for a 95% release: {needed:.5f}")
assert round(needed, 5) == .99744

# A shared outage caps the release no matter how fast the workers are.
rng = np.random.default_rng(23)
nights = 200_000
outage = rng.random(nights) < .06
shards_ok = (rng.random((nights, 20)) < .999).all(axis=1)
on_time = (~outage & shards_ok).mean()
print(f"simulated on-time releases with a 6% shared outage: {on_time:.3f}")
assert on_time < .94 < .95

# Compute is one cost dimension among several (illustrative currency units).
compute = 8 * (45 / 60) * 1.20
print(f"compute for 8 workers x 45 min at 1.20 per hour: {compute:.2f}")
assert round(compute, 2) == 7.20
