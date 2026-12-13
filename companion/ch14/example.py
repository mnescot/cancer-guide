from math import exp, log, sqrt


def reporting(a, b, c, d):
    cells = (a, b, c, d)
    if min(cells) <= 0:
        raise ValueError("sparse table requires review")
    r = a * d / (b * c)
    se = sqrt(sum(1 / x for x in cells))
    return tuple(round(exp(log(r) + z * se), 2)
                 for z in (-1.96, 0, 1.96))


print(reporting(8, 92, 20, 480))
assert reporting(8, 92, 20, 480)[1] == 2.09
