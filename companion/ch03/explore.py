for capacity in range(1, 5):
    print(capacity, select(usual, capacity), select(benefit, capacity))
assert select(usual, 4)[1] == select(benefit, 4)[1]
