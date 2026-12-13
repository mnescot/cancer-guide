"""Score a surgical phase detector by events and by the clock it runs on."""
import numpy as np

seconds = 3600                                       # a 60-minute recording
truth = np.zeros(seconds, dtype=bool)
truth[1000:1180] = True                              # one 180-second phase

# 1. Frame accuracy rewards a detector that never finds the phase.
never = np.zeros(seconds, dtype=bool)
print("frame accuracy of 'never':", (never == truth).mean())
assert (never == truth).mean() == 0.95


# 2. Segment-level scoring: overlap and onset error of one interval.
def temporal_iou(true, predicted):
    (a, b), (c, d) = true, predicted
    overlap = max(0, min(b, d) - max(a, c))
    return overlap / ((b - a) + (d - c) - overlap)


for predicted in [(120, 180), (80, 140)]:
    print(predicted, "IoU", temporal_iou((100, 160), predicted),
          "onset error", predicted[0] - 100, "s")
assert temporal_iou((100, 160), (120, 180)) == 0.5
assert temporal_iou((100, 160), (80, 140)) == 0.5


# 3. The clock. Smooth noisy per-second scores with a 31-second window that
#    is either centered (uses 15 future seconds) or trailing (past only).
rng = np.random.default_rng(18)
score = np.clip(0.2 + 0.6 * truth + rng.normal(0, 0.25, seconds), 0, 1)
window = 31
padded = np.concatenate([np.full(window - 1, score[0]), score])
trailing = np.convolve(padded, np.ones(window) / window, mode="valid")
centered = np.roll(trailing, -(window // 2))         # peeks at the future


def first_onset(smoothed, threshold=0.5):
    return int(np.argmax(smoothed >= threshold))


onset_centered, onset_trailing = first_onset(centered), first_onset(trailing)
print("true onset 1000 s; centered", onset_centered,
      "s; trailing", onset_trailing, "s")
assert onset_trailing - onset_centered == window // 2
assert abs(onset_centered - 1000) <= 5 < onset_trailing - 1000
