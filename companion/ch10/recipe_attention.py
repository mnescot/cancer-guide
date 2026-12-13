# Verify the gradient of a trainable attention pool by finite differences.
def objective(scores, target):
    value, alpha = pool(h, scores)
    residual = value - target
    gradient = alpha * ((h - value) @ residual)
    return residual @ residual / 2, gradient


target = np.array([.8, .2])
start, grad = objective(s, target)
eps = 1e-5
numerical = [(objective(s+d, target)[0] - objective(s-d, target)[0])
             / (2*eps) for d in eps*np.eye(2)]
np.testing.assert_allclose(grad, numerical, atol=1e-7)
params = s.copy()
for i in range(50):
    params -= .5 * objective(params, target)[1]
print("loss before and after", start, objective(params, target)[0])
assert objective(params, target)[0] < start / 100
