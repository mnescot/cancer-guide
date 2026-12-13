# Simulated risks under two alternative actions.
names = ["A", "B", "C", "D"]
usual = [0.50, 0.20, 0.32, 0.18]
called = [0.49, 0.10, 0.30, 0.11]
benefit = [a - b for a, b in zip(usual, called)]


def select(scores, k):
    order = sorted(range(len(scores)),
                   key=scores.__getitem__, reverse=True)
    return "".join(names[i] for i in order[:k]), round(
        sum(benefit[i] for i in order[:k]), 3)


print(select(usual, 2), select(benefit, 2))
assert select(benefit, 2) == ("BD", 0.17)
