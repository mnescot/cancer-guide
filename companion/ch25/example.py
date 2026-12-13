from datetime import date

# Illustrative partition inventory, bytes in GiB units.
parts = {date(2025, 1, d): 4 for d in range(1, 11)}


def estimate(start, stop, cap):
    if stop <= start or type(cap) is not int or cap < 0:
        raise ValueError("invalid date range or cap")
    amount = sum(v for k, v in parts.items() if start <= k < stop)
    if amount > cap:
        raise ValueError("scan exceeds project budget")
    return amount


start = date(2025, 1, 2)
stop = date(2025, 1, 5)
print(estimate(start, stop, 12))
assert estimate(start, stop, 12) == 12
