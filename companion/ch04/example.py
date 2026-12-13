def screen(n, prevalence, sensitivity=.90, specificity=.95):
    tp = n * prevalence * sensitivity
    fp = n * (1 - prevalence) * (1 - specificity)
    return tp, fp


def net(tp, fp, n, t):
    assert 0 < t < 1
    return (tp - fp * t / (1 - t)) / n


n = 10_000
tp, fp = screen(n, .01)
print(round(tp / (tp + fp), 3), round(net(tp, fp, n, .1), 4))
assert round(tp + fp) == 585
