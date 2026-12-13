# Relabel deaths as censoring: the result is one minus Kaplan-Meier.
wrong = [(t, "C" if k == "D" else k) for t, k in rows]
observed = list(estimate(rows))[-1][3]
hypothetical = list(estimate(wrong))[-1][3]
print(observed, hypothetical)
assert hypothetical > observed
