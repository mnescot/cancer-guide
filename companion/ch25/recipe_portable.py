# Compare two exports of one cohort as typed records, not as bytes.
import hashlib
from datetime import datetime, timezone

# The same three records as exported by two systems: different row
# order, different UTC offsets, and "" where the other has None.
export_a = [("E00002", "2025-01-04T23:30:00-05:00", 0.42, None),
            ("E00001", "2025-01-04T09:00:00+00:00", 0.10, "C50"),
            ("E00003", "2025-01-05T04:30:00+00:00", 0.77, "C34")]
export_b = [("E00001", "2025-01-04T10:00:00+01:00", 0.1, "C50"),
            ("E00002", "2025-01-05T04:30:00+00:00", 0.42, ""),
            ("E00003", "2025-01-05T05:30:00+01:00", 0.770, "C34")]


def raw_digest(rows):
    return hashlib.sha256(repr(rows).encode()).hexdigest()[:12]


def canonical(rows):
    """Sort by key, express instants in UTC, and treat '' as missing."""
    out = []
    for key, stamp, score, code in sorted(rows):
        instant = datetime.fromisoformat(stamp).astimezone(timezone.utc)
        out.append((key, instant.isoformat(), round(score, 6), code or None))
    return out


print("byte digests:", raw_digest(export_a), raw_digest(export_b))
assert raw_digest(export_a) != raw_digest(export_b)
assert canonical(export_a) == canonical(export_b)
print("typed records agree after canonicalization")

# The local calendar date is not the instant: E00002 was released on
# 4 January local time but on 5 January UTC, after a 5 January 00:00 cutoff.
cutoff = datetime(2025, 1, 5, tzinfo=timezone.utc)
local_date = export_a[0][1][:10]
instant = datetime.fromisoformat(export_a[0][1])
print("local date", local_date, "| before the UTC cutoff:", instant < cutoff)
assert local_date == "2025-01-04" and not instant < cutoff
