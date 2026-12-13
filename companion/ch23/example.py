import hashlib
import json

job = dict(bucket="demo", key="part-4", version="v2",
           transform="r3", model="digest-A")


def identity(spec):
    raw = json.dumps(spec, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode()).hexdigest()


ledger = {}
for event in [job, job.copy(), dict(job, version="v3")]:
    ledger.setdefault(identity(event), "pending")
print(len(ledger), identity(job)[:12])
assert len(ledger) == 2
