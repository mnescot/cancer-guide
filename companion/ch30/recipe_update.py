"""A record can change while every identifier remains the same."""
from dataclasses import asdict
from hashlib import sha256
import json


def fingerprint(extracted):
    payload = {key: asdict(row) for key, row in extracted.items()}
    data = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return sha256(data.encode("utf-8")).hexdigest()


v2 = dict(rows, R6=replace(rows["R6"], policy=12))
changed_ids = sorted(k for k in rows if rows[k] != v2[k])
assert fingerprint(rows) == fingerprint(dict(reversed(list(rows.items()))))
assert fingerprint(rows) != fingerprint(v2)
revised, _, _ = screen(report_ids, v2)
new_mean = mean(r.policy - r.usual for r in revised.values())
print("changed", changed_ids, "revised mean", round(new_mean, 3))
assert isclose(new_mean, -1 / 3)
