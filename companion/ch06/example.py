# Expected results of one screening round, and what a referral is worth.
def screen(n, prevalence, sensitivity=.90, specificity=.95):
    """Expected true and false positives among n people screened."""
    tp = n * prevalence * sensitivity
    fp = n * (1 - prevalence) * (1 - specificity)
    return tp, fp


def net(tp, fp, n, t):
    """Net benefit per person at threshold probability t."""
    assert 0 < t < 1
    return (tp - fp * t / (1 - t)) / n


n = 10_000
tp, fp = screen(n, .01)
# Positive predictive value, then net benefit at a threshold of 10%.
print(round(tp / (tp + fp), 3), round(net(tp, fp, n, .1), 4))
assert round(tp + fp) == 585
