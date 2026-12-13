print(summarize(alerts, onsets, 3))
assert summarize(alerts, onsets, 3) == (1, 3, 4)


def exclusive_hits(hours, events, window):
    available = sorted(hours)
    matched = 0
    for onset in sorted(events):
        eligible = [t for t in available if onset - window <= t < onset]
        if eligible:
            available.remove(eligible[0])
            matched += 1
    return matched


assert summarize([4], [5, 8], 6)[0] == 2
assert exclusive_hits([4], [5, 8], 6) == 1
