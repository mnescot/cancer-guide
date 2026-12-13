# Leases, fencing tokens and one release from at-least-once delivery.
import random


class ConditionFailed(Exception):
    """Raised when a conditional write finds the item changed."""


class Ledger:
    """In-memory stand-in for a table that supports conditional writes."""

    def __init__(self):
        self.items = {}

    def reserve(self, work_id, owner, now, ttl=300):
        """Take the lease if it is free or expired; return a fencing token."""
        item = self.items.get(work_id)
        if item is None:                             # first delivery
            self.items[work_id] = dict(state="leased", owner=owner, token=1,
                                       expires=now + ttl, result=None)
            return 1
        if item["state"] == "done" or item["expires"] > now:
            return None                              # duplicate: do no work
        item.update(owner=owner, token=item["token"] + 1, expires=now + ttl)
        return item["token"]                         # takeover, higher token

    def commit(self, work_id, token, result):
        """Publish a result only if the caller still holds the lease."""
        item = self.items[work_id]
        if item["state"] != "leased" or item["token"] != token:
            raise ConditionFailed(f"{work_id}: token {token} is stale")
        item.update(state="done", result=result)


# 1. A paused worker must not overwrite its successor.
ledger = Ledger()
token_a = ledger.reserve("shard-07", "worker-A", now=0)
token_b = ledger.reserve("shard-07", "worker-B", now=400)   # lease expired
ledger.commit("shard-07", token_b, "attempt-2/part.csv")
try:
    ledger.commit("shard-07", token_a, "attempt-1/part.csv")
except ConditionFailed as error:
    print("rejected:", error)
assert ledger.items["shard-07"]["result"] == "attempt-2/part.csv"

# 2. Twenty shards of 600 episodes, each notification delivered 1-3 times.
rng = random.Random(23)
episodes = [f"E{i:05}" for i in range(12_000)]
shards = {f"shard-{s:02}": episodes[s * 600:(s + 1) * 600] for s in range(20)}
deliveries = [name for name in shards for _ in range(rng.randint(1, 3))]
rng.shuffle(deliveries)

ledger, launches, outputs = Ledger(), 0, {}
for clock, name in enumerate(deliveries):
    token = ledger.reserve(name, "worker", now=clock)
    if token is None:
        continue                                     # already being handled
    launches += 1
    path = f"{name}/attempt-{token}/part.csv"        # never shared
    # An episode with no usable input gets a documented rejection.
    outputs[path] = {e: ("rejected" if int(e[1:]) % 97 == 0 else "scored")
                     for e in shards[name]}
    ledger.commit(name, token, path)
print(f"{len(deliveries)} deliveries, {launches} launches")
assert launches == len(shards) == 20


def validate_release(eligible, scored, rejected):
    """Every eligible key has exactly one disposition."""
    if len(scored) != len(set(scored)) or len(rejected) != len(set(rejected)):
        raise ValueError("duplicate key inside a disposition")
    if set(scored) & set(rejected):
        raise ValueError("a key is both scored and rejected")
    if set(scored) | set(rejected) != set(eligible):
        raise ValueError("dispositions do not cover the eligible set")
    return dict(scored=len(scored), rejected=len(rejected))


# 3. Assemble the release from committed pointers only, then validate it.
accepted = [outputs[item["result"]] for item in ledger.items.values()]
scored = [e for part in accepted for e, d in part.items() if d == "scored"]
rejected = [e for part in accepted for e, d in part.items() if d != "scored"]
print(validate_release(episodes, scored, rejected))

# Matching totals are not enough: drop one key and repeat another.
broken = scored[1:] + [scored[1]]
assert len(broken) == len(scored)
try:
    validate_release(episodes, broken, rejected)
except ValueError as error:
    print("rejected:", error)
else:
    raise AssertionError("an incomplete release was accepted")
