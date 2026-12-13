from itertools import product


def conjunction(items):
    if False in items:
        return False
    return None if None in items else True


def disjunction(items):
    if True in items:
        return True
    return None if None in items else False


def review(a, b, c):
    return conjunction([a, disjunction([b, c])])


cases = list(product([True, False, None], repeat=3))
results = [review(*row) for row in cases]
print(results.count(True), results.count(None))
assert review(True, False, None) is None
