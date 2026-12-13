# Judge whether a quoted sentence supports a typed claim (a rules baseline).
from dataclasses import dataclass


@dataclass(frozen=True)
class Claim:
    concept: str        # what is asserted, for example "condition Z"
    experiencer: str    # "patient" or "family"
    assertion: str      # "present" or "absent"


# Cues act on what follows them in the same sentence, as in NegEx.
NEGATION = ("no evidence of", "negative for", "ruled out", "denies", "no ")
FAMILY = ("family history", "mother", "father", "sister", "brother")
HYPOTHETICAL = ("evaluate for", "rule out", "concern for", "if ")


def read(sentence, concept):
    """What the sentence says about the concept: (experiencer, assertion)."""
    text = sentence.lower()
    at = text.find(concept.lower())
    if at < 0:
        return None
    before = text[:at]
    experiencer = "family" if any(c in before for c in FAMILY) else "patient"
    if any(cue in before for cue in HYPOTHETICAL):
        return experiencer, "uncertain"
    negated = any(cue in before for cue in NEGATION)
    return experiencer, "absent" if negated else "present"


def judge(claim, sentence):
    """Label the pair: supported, contradicted, or not enough evidence."""
    found = read(sentence, claim.concept)
    if found is None or found[1] == "uncertain":
        return "not enough evidence"
    if found[0] != claim.experiencer:
        return "not enough evidence"    # about someone else: says nothing
    return "supported" if found[1] == claim.assertion else "contradicted"


has_z = Claim("condition Z", "patient", "present")
for key, (owner, hour, sentence) in docs.items():
    print(f"{key} {sentence!r:34} -> {judge(has_z, sentence)}")

# The quotation check of example.py passes for d2, yet d2 refutes the claim.
assert evidence("P", 6, "d2", 15, 26, "condition Z")
assert judge(has_z, docs["d2"][2]) == "contradicted"
assert judge(has_z, docs["d1"][2]) == "not enough evidence"
assert judge(has_z, docs["d3"][2]) == "supported"
recurrence = Claim("recurrence", "patient", "present")
assert judge(recurrence, "Evaluate for recurrence.") == "not enough evidence"
assert judge(recurrence, "No evidence of recurrence.") == "contradicted"
# Rules are brittle: a cue after the concept is outside this reader's scope.
print(judge(has_z, "Condition Z was excluded."))
assert judge(has_z, "Condition Z was excluded.") == "supported"   # wrong!
