"""Two calculations for evaluating an assisted review pipeline."""
from math import prod

# 1. End-to-end reliability. Each figure is the success rate of a stage
#    measured on cases in which every earlier stage was already correct.
stages = {"link specimen": 0.98, "normalize finding": 0.97,
          "retrieve evidence": 0.90, "preserve qualifiers": 0.95}
end_to_end = prod(stages.values())
print(f"all four stages correct: {end_to_end:.3f}")
assert round(end_to_end, 3) == 0.813

for name, p in stages.items():
    better = dict(stages, **{name: min(1.0, p + 0.03)})
    gain = prod(better.values()) - end_to_end
    print(f"  +3 points on {name:20} -> {100 * gain:4.1f} points end to end")
gain = {name: prod(dict(stages, **{name: min(1.0, p + 0.03)}).values())
        - end_to_end for name, p in stages.items()}
assert round(gain["retrieve evidence"], 3) == 0.027
assert round(gain["link specimen"], 3) == 0.017


# 2. Reliance. Each reader answers before and after seeing the draft.
def reliance(before, after):
    """Classify paired answers (True = correct) into four kinds of change."""
    pairs = list(zip(before, after))
    wrong_first = sum(not b for b, _ in pairs)
    right_first = len(pairs) - wrong_first
    helped = sum(not b and a for b, a in pairs)       # incorrect -> correct
    harmed = sum(b and not a for b, a in pairs)       # correct -> incorrect
    return {"final accuracy": sum(a for _, a in pairs) / len(pairs),
            "correction rate": helped / wrong_first,
            "damage rate": harmed / right_first,
            "helped": helped, "harmed": harmed}


# 100 simulated decisions: 80 right at first, 8 of those then spoiled;
# 20 wrong at first, 12 of those then corrected.
before = [True] * 80 + [False] * 20
after = [False] * 8 + [True] * 72 + [True] * 12 + [False] * 8
result = reliance(before, after)
print(result)
assert result == {"final accuracy": 0.84, "correction rate": 0.6,
                  "damage rate": 0.1, "helped": 12, "harmed": 8}
