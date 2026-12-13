case = {"disease": "H1", "marker": "M1", "period": 4}
records = [
    ("A", "H2", "M1", 2, 6),
    ("B", "H1", "M1", 2, 4),
    ("C", "H1", "M1", 3, 6),
]


def retrieve(c, records):
    if not c.get("disease") or not c.get("marker"):
        return None
    if type(c.get("period")) is not int:
        return None
    return [key for key, disease, marker, begin, end in records
            if c["disease"] == disease and c["marker"] == marker
            and begin <= c["period"] < end]


print(retrieve(case, records))
assert retrieve(case, records) == ["C"]
