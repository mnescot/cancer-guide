def evaluate(score, slots):
    matrix = score.reshape(-1, 12)
    order = np.argsort(-matrix, axis=1, kind="stable")
    chosen = order[:, :slots]
    labels = y[late].reshape(-1, 12)
    hits = np.take_along_axis(labels, chosen, axis=1)
    daily = hits.sum(axis=1)
    return daily, daily.sum()/labels.sum(), hits.mean()


def compare(slots):
    candidate, capture, yield_ = evaluate(p, slots)
    base, reference, _ = evaluate(use[late], slots)
    delta = candidate - base
    samples = np.random.default_rng(9).choice(
        delta, size=(5000, len(delta))).mean(axis=1)
    ci = np.quantile(samples, [.025, .975])
    return np.round([capture, reference, yield_,
                     delta.mean(), *ci], 4)


print("capture, reference, yield, difference, interval")
print(compare(3))
print(compare(12))
assert np.allclose(compare(12)[3:], 0)
assert np.isfinite(p).all()
print("predicted / observed", p.mean(), y[late].mean())
print("constant Brier", np.mean((y[train].mean()-y[late])**2))
for mask in (missing[late], ~missing[late]):
    print(mask.sum(), p[mask].mean(), y[late][mask].mean())
