X = X + rng.normal(0, 0.01, X.shape)
assert len(np.unique(X, axis=0)) == len(X)
print(accuracy(KFold(4, shuffle=True, random_state=3)),
      accuracy(GroupKFold(4)))
