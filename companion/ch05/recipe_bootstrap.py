# Whose average, and whose uncertainty? Rows versus patients.
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import log_loss, roc_auc_score
from sklearn.model_selection import GroupKFold, cross_val_predict

# The hand example: one patient with 20 records, four with one record each.
records = np.array([20, 1, 1, 1, 1])
mean_loss = np.array([0.1, 0.6, 0.6, 0.6, 0.6])
by_row = float((records * mean_loss).sum() / records.sum())
by_patient = float(mean_loss.mean())
print(f"row-weighted {by_row:.3f}, patient-weighted {by_patient:.3f}")
assert (round(by_row, 3), by_patient) == (0.183, 0.5)

# A cohort in which half the people have ten visits and half have two.
draw = np.random.default_rng(11)
visits = np.where(np.arange(120) < 60, 10, 2)
pid = np.repeat(np.arange(120), visits)
trait = draw.normal(size=120)                        # stable per person
outcome = (draw.random(120) < 1 / (1 + np.exp(-1.5 * trait)))[pid].astype(int)
noise = np.where(visits[pid] == 10, 0.5, 2.0)        # sparse records: noisier
obs = np.column_stack([trait[pid] + draw.normal(0, noise),
                       draw.normal(size=len(pid))])

# Out-of-fold predictions: every row is scored by a model that never saw
# any visit from the same person.
oof = cross_val_predict(LogisticRegression(), obs, outcome, groups=pid,
                        cv=GroupKFold(n_splits=5),
                        method="predict_proba")[:, 1]
row_loss = log_loss(outcome, oof)
person_weight = 1 / visits[pid]                      # each person sums to 1
patient_loss = log_loss(outcome, oof, sample_weight=person_weight)
print(f"log loss per row {row_loss:.3f}, per patient {patient_loss:.3f}")


def interval(resample, repeats=500):
    """Percentile interval for AUC from `repeats` bootstrap resamples."""
    stats = []
    for _ in range(repeats):
        rows = resample()
        if outcome[rows].min() != outcome[rows].max():   # need both classes
            stats.append(roc_auc_score(outcome[rows], oof[rows]))
    low, high = np.percentile(stats, [2.5, 97.5])
    return round(float(low), 3), round(float(high), 3)


rows_of = [np.flatnonzero(pid == p) for p in range(120)]


def sample_rows():
    return draw.integers(0, len(pid), len(pid))


def sample_patients():
    """Draw people with replacement and keep each one's whole history."""
    return np.concatenate([rows_of[p] for p in draw.integers(0, 120, 120)])


naive_ci, cluster_ci = interval(sample_rows), interval(sample_patients)
print(f"AUC {roc_auc_score(outcome, oof):.3f}")
print(f"row bootstrap {naive_ci}, patient bootstrap {cluster_ci}")
width = [hi - lo for lo, hi in (naive_ci, cluster_ci)]
assert width[1] > 1.3 * width[0]
