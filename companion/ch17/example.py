# Simulated alert hours and adjudicated episode onsets.
alerts = [1, 2, 3, 15, 32, 33]
onsets = [5, 21, 48]


def summarize(hours, events, window):
    hits = [any(e - window <= t < e for t in hours)
            for e in events]
    false = sum(not any(e - window <= t < e for e in events)
                for t in hours)
    return sum(hits), len(events), false


print(summarize(alerts, onsets, 6))
assert summarize(alerts, onsets, 6) == (2, 3, 2)
