# Trial matching as a pipeline of nested filters, evaluated on its own
# denominator. Each stage keeps a subset of what the previous stage passed, so
# the fraction delivered on time is a product of nested conditional rates, NOT a
# product of three unrelated accuracies.
STAGES = [
    ("reviewable pairs on the local roster", 50),
    ("returned by retrieval",                40),
    ("retained after criterion review",      35),
    ("reached a coordinator before slot closed", 28),
]


def stage_rates():
    """Pass rate of each stage given the previous stage's survivors."""
    rates = []
    for (_, kept), (_, prev) in zip(STAGES[1:], STAGES):
        rates.append(kept / prev)
    return rates


def fraction_on_time():
    """Nested product: final survivors over the starting denominator."""
    return STAGES[-1][1] / STAGES[0][1]


rates = stage_rates()
print("stage pass rates:", [round(r, 3) for r in rates])
print(f"fraction delivered on time: {fraction_on_time():.2f}")

# The nested product equals the end-to-end survival fraction, since the
# denominators telescope: (40/50)*(35/40)*(28/35) = 28/50.
assert abs((40 / 50) * (35 / 40) * (28 / 35) - fraction_on_time()) < 1e-12
assert fraction_on_time() == 0.56
