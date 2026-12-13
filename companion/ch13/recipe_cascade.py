# Score a retrieve-read-release cascade with explicit denominators.
import numpy as np


def cascade(questions, source_available, retrieved, supported, abstained_ok):
    """Stage-wise rates for an evidence-bound question-answering system."""
    return {
        "retrieval recall": retrieved / source_available,
        "reading accuracy": supported / retrieved,
        "answerable": supported / source_available,
        "all questions": supported / questions,
        "with abstention": (supported + abstained_ok) / questions,
    }


rates = cascade(200, 180, 144, 126, 20)
for name, value in rates.items():
    print(f"{name:17} {value:.3f}")
assert np.isclose(rates["answerable"],
                  rates["retrieval recall"] * rates["reading accuracy"])
assert [round(rates[k], 2) for k in ("answerable", "all questions",
                                     "with abstention")] == [0.7, 0.63, 0.73]

# Selective release: 300 drafted answers from 60 patients, five each. A
# checker gives every draft a score; drafts below a threshold are withheld.
rng = np.random.default_rng(13)
patient = np.repeat(np.arange(60), 5)
is_supported = rng.random(300) < 0.75
score = np.where(is_supported, rng.beta(5, 2, 300), rng.beta(2, 3, 300))


def release(threshold, rows=slice(None)):
    """Coverage and supported fraction among drafts at or above threshold."""
    out = score[rows] >= threshold
    return out.mean(), is_supported[rows][out].mean()


for threshold in (0.0, 0.5, 0.7):
    coverage, precision = release(threshold)
    print(f"threshold {threshold:.1f}: released {coverage:.2f}, "
          f"supported among released {precision:.2f}")

# Uncertainty: resample patients, not answers, because one person's answers
# share documents and so succeed or fail together.
rows_of = [np.flatnonzero(patient == p) for p in range(60)]
boot = []
for _ in range(1000):
    rows = np.concatenate([rows_of[p] for p in rng.integers(0, 60, 60)])
    boot.append(release(0.5, rows)[1])
low, high = np.percentile(boot, [2.5, 97.5])
print(f"supported among released at 0.5: 95% interval {low:.2f} to {high:.2f}")
assert release(0.7)[1] > release(0.0)[1] and release(0.7)[0] < 1
