docs = {
    "d1": ("P", 2, "Family history of condition Z."),
    "d2": ("P", 5, "No evidence of condition Z."),
    "d3": ("Q", 1, "Condition Z confirmed."),
}


def evidence(patient, hour, doc, start, end, quote):
    if doc not in docs or not isinstance(quote, str):
        return False
    if not quote.strip():
        return False
    owner, release, text = docs[doc]
    return (owner == patient and release <= hour
            and 0 <= start < end <= len(text)
            and text[start:end] == quote)


assert not evidence("P", 4, "d3", 0, 11, "Condition Z")
assert not evidence("P", 4, "d2", 15, 26, "condition Z")
print(evidence("P", 6, "d2", 15, 26, "condition Z"))
