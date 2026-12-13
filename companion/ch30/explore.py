"""Reviewers extracted one outcome per report, 100 people per arm."""
from statistics import mean


@dataclass(frozen=True)
class Row:
    trial: str
    randomized: bool
    days: int
    policy: int
    usual: int


rows = {
    "R1": Row("A", True, 7, 8, 18),
    "R2": Row("A", True, 7, 8, 18),
    "R3": Row("B", True, 7, 14, 10),
    "R4": Row("D", False, 7, 5, 15),
    "R5": Row("E", True, 30, 24, 30),
    "R6": Row("C", True, 7, 15, 7),
}


def screen(ids, extracted):
    if set(ids) != set(extracted):
        raise ValueError("unreconciled reports")
    included, excluded, links = {}, {}, {}
    for key in ids:
        r = extracted[key]
        if not r.trial or type(r.randomized) is not bool:
            raise ValueError("unresolved design")
        if type(r.days) is not int or r.days <= 0:
            raise ValueError("unresolved horizon")
        if any(type(v) is not int or not 0 <= v <= 100
               for v in (r.policy, r.usual)):
            raise ValueError("invalid events")
        if not r.randomized:
            excluded[key] = "observational"
        elif r.days != 7:
            excluded[key] = "wrong horizon"
        else:
            if r.trial in included and included[r.trial] != r:
                raise ValueError("conflicting counts")
            included[r.trial] = r
            links[key] = r.trial
    return included, excluded, links


trials, excluded, links = screen(report_ids, rows)
rd = {k: r.policy - r.usual for k, r in trials.items()}
by_report = mean(rd[t] for t in links.values())
by_trial = mean(rd.values())
print("excluded", excluded, "linked", links)
print("percentage points", by_report, round(by_trial, 3))
assert rd == {"A": -10, "B": 4, "C": 8}
