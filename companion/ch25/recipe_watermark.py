# Incremental refresh: two clocks, a watermark and a failed run.
from datetime import date

# A report released on Monday reaches the warehouse on Thursday.
report = dict(released=date(2025, 1, 6), ingested=date(2025, 1, 9))
thursday = date(2025, 1, 9)
by_release = report["released"] == thursday      # "rows released today"
by_ingest = report["ingested"] == thursday       # "rows that arrived today"
print("Thursday increment sees the report:",
      dict(by_release_date=by_release, by_ingest_date=by_ingest))
assert by_ingest and not by_release


def run(revisions, low, high, published, crash=False):
    """Process sequence numbers in (low, high]; return the new watermark."""
    batch = [r for r in revisions if low < r <= high]
    if crash:
        return low                               # nothing was committed
    published.update(batch)                      # idempotent: a set
    return high                                  # advance only on commit


revisions = list(range(1, 132))                  # 131 is a late correction
published = set(range(1, 101))                   # watermark 100 is committed

# Plan A: the run over (100, 130] fails half way, then is retried whole.
mark = run(revisions, 100, 130, published, crash=True)
assert mark == 100                               # same inputs still eligible
mark = run(revisions, mark, 130, published)
mark = run(revisions, mark, 131, published)      # next run takes 131
assert published == set(range(1, 132)) and mark == 131

# The losing plan: move the watermark before the release commits.
lost = set(range(1, 101)) | set(range(101, 116))   # only half was emitted
wrong_mark = 130                                 # advanced too early
lost.update(r for r in revisions if wrong_mark < r <= 131)
missing = sorted(set(range(1, 132)) - lost)
print(f"premature watermark loses {len(missing)} revisions:",
      missing[0], "to", missing[-1])
assert missing == list(range(116, 131))
