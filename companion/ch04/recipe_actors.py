# Two consumers of one feed: a clinician portal and an analytics warehouse.
from collections import namedtuple

# `portal` and `warehouse` hold the hour at which each consumer first had
# the message. A value of None marks a withdrawal.
Message = namedtuple("Message", "key event rev value portal warehouse")
feed = [
    Message("marker", 2, 1, 61.0, portal=5, warehouse=8),
    Message("marker", 2, 2, None, portal=10, warehouse=13),
    # Revision 2 reaches the warehouse first; revision 1 is replayed later.
    Message("hgb", 1, 1, 9.1, portal=2, warehouse=9),
    Message("hgb", 1, 2, 8.4, portal=7, warehouse=8),
]


def view(consumer, t):
    """The latest authoritative message per fact that `consumer` holds at t."""
    latest = {}
    for m in feed:
        if getattr(m, consumer) > t:               # 1. visibility
            continue
        if m.key not in latest or m.rev > latest[m.key].rev:
            latest[m.key] = m                      # 2. authority: revision
    return latest


def state(consumer, key, t):
    m = view(consumer, t).get(key)
    if m is None or m.event > t:                   # 3. eligibility
        return "nothing"
    return "withdrawn" if m.value is None else m.value


for t in (6, 9, 11, 14):
    print(f"hour {t:2}: portal {state('portal', 'marker', t)!s:9} "
          f"warehouse {state('warehouse', 'marker', t)}")
assert [state("warehouse", "marker", t) for t in (6, 9, 11, 14)] == [
    "nothing", 61.0, 61.0, "withdrawn"]
# The replayed revision 1 must not displace revision 2 at hour 9.
assert state("warehouse", "hgb", 8) == state("warehouse", "hgb", 9) == 8.4

# Stale exposure: hours when the warehouse still serves a withdrawn value.
stale = [t for t in range(24) if state("portal", "marker", t) == "withdrawn"
         and state("warehouse", "marker", t) == 61.0]
print("stale hours:", stale)
for name, runs in [("daily at 08:00", [8]), ("hourly", range(24))]:
    print(f"{name:14} scoring runs on a stale value:",
          len(set(runs) & set(stale)))
assert stale == [10, 11, 12]
