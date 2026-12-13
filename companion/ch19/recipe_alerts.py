"""Replay an hourly alert policy and report what a ward would experience."""
import numpy as np

# 1. Repeated chances. A 1% false-flag chance each hour, for 24 hours.
any_flag_if_independent = 1 - 0.99 ** 24
print(f"P(at least one false flag in a day) = {any_flag_if_independent:.3f};"
      f" expected flags per day = {24 * 0.01:.2f}")
assert round(any_flag_if_independent, 3) == 0.214

# 2. Two denominators for the same unmatched alerts.
for label, people, days, unmatched in [("short stay", 50, 2, 10),
                                       ("long stay", 10, 10, 20)]:
    print(f"{label}: {unmatched / people:.1f} per person, "
          f"{unmatched / (people * days):.2f} per patient-day")
assert (10 / 50, 10 / 100, 20 / 10, 20 / 100) == (0.2, 0.1, 2.0, 0.2)


# 3. Replay. Scores arrive hourly; an alert fires when the score crosses the
#    threshold and no alert has fired in the previous `quiet` hours.
def replay(scores, threshold, quiet):
    fired, last = [], None
    for hour, s in enumerate(scores):
        if s >= threshold and (last is None or hour - last > quiet):
            fired.append(hour)
            last = hour
    return fired


def simulate(rng, hours=96, onset=None):
    """Autocorrelated noise, plus a ramp over the 8 hours before an onset."""
    noise = np.zeros(hours)
    for h in range(1, hours):
        noise[h] = 0.8 * noise[h - 1] + rng.normal(0, 0.12)
    ramp = np.zeros(hours)
    if onset is not None:
        ramp[onset - 8:onset] = np.linspace(0.1, 0.7, 8)
        ramp[onset:] = 0.7
    return 0.2 + noise + ramp


def evaluate(quiet, window=6, threshold=0.6, seed=19):
    rng = np.random.default_rng(seed)
    covered = events = false_alerts = total = 0
    patient_days, leads = 0.0, []
    for patient in range(60):
        onset = int(rng.integers(24, 90)) if patient < 20 else None
        scores = simulate(rng, onset=onset)
        observed = onset if onset is not None else len(scores)
        alerts = [h for h in replay(scores, threshold, quiet) if h < observed]
        patient_days += observed / 24            # time at risk before onset
        early = [h for h in alerts if onset is not None
                 and onset - window <= h < onset]
        total += len(alerts)
        false_alerts += len(alerts) - len(early)
        if onset is not None:
            events += 1
            covered += bool(early)
            leads += [onset - early[0]] if early else []
    return {"sensitivity": covered / events,
            "false per patient-day": round(false_alerts / patient_days, 2),
            "median lead (h)": float(np.median(leads)),
            "alerts": total}


every_hour, with_quiet = evaluate(quiet=0), evaluate(quiet=6)
print("no suppression:  ", every_hour)
print("6 h quiet period:", with_quiet)
assert with_quiet["false per patient-day"] < every_hour["false per patient-day"]
assert with_quiet["sensitivity"] <= every_hour["sensitivity"]
