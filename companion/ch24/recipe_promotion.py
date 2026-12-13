# Bind an approval to exact artifacts, then compare two releases.
import hashlib
import hmac
import json


def digest(data):
    return "sha256:" + hashlib.sha256(data).hexdigest()


def canonical(mapping):
    return json.dumps(mapping, sort_keys=True, separators=(",", ":")).encode()


def sign(statement, key):
    """Stand-in for a real signature made by the approver's identity."""
    return hmac.new(key, canonical(statement), hashlib.sha256).hexdigest()


# Synthetic artifacts: the bytes are placeholders for real files.
artifacts = dict(model=b"weights v7", image=b"python 3.12 + scorer 4",
                 schema=b"episode_id,age,stage,lab_a")
REVIEW_KEY = b"held only by the review service"
statement = dict(subject={k: digest(v) for k, v in artifacts.items()},
                 submitter="developer", approver="reviewer",
                 rollback="risk:6")
approval = dict(statement=statement, signature=sign(statement, REVIEW_KEY))


def promote(candidate, approval, key=REVIEW_KEY):
    """Return the reasons to refuse promotion (an empty list means go)."""
    stated, reasons = approval["statement"], []
    if not hmac.compare_digest(approval["signature"], sign(stated, key)):
        reasons.append("approval record is not authentic")
    for name, data in candidate.items():
        if stated["subject"].get(name) != digest(data):
            reasons.append(f"{name} differs from the approved artifact")
    if stated["approver"] == stated["submitter"]:
        reasons.append("submitter approved their own release")
    if not stated.get("rollback"):
        reasons.append("no rollback target")
    return reasons


print("approved build:", promote(artifacts, approval) or "promote")
rebuilt = dict(artifacts, image=b"python 3.12 + scorer 4 + hotfix")
print("rebuilt image: ", promote(rebuilt, approval))
forged = dict(statement=dict(statement, approver="developer"),
              signature=approval["signature"])
print("edited record: ", promote(artifacts, forged))
assert promote(artifacts, approval) == []
assert promote(rebuilt, approval) == ["image differs from the approved "
                                      "artifact"]
assert len(promote(artifacts, forged)) == 2

# Two releases scored on boundary fixtures: close numbers, different actions.
fixtures = ["on-cutoff", "unseen-code", "missing-lab", "corrected", "typical"]
current = [0.50001, 0.31000, 0.72000, 0.18000, 0.44000]
candidate = [0.49999, 0.31001, 0.72000, 0.18000, 0.44001]
largest = max(abs(a - b) for a, b in zip(current, candidate))
flips = [name for name, a, b in zip(fixtures, current, candidate)
         if (a >= 0.5) != (b >= 0.5)]
print(f"largest difference {largest:.5f}; decisions changed for {flips}")
assert largest < 1e-4 and flips == ["on-cutoff"]
