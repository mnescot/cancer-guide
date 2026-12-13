"""Reproduce review calculations and exercise failure paths in the labs."""
from contextlib import redirect_stdout
from io import StringIO
from math import isclose, log, hypot
from pathlib import Path
import sqlite3
import numpy as np

root = Path(__file__).resolve().parents[1]


def lab(chapter, *extras):
    folder = root / "companion" / f"ch{chapter:02}"
    scope = {}
    for name in ("example", *extras):
        f = folder / (name + ".py")
        with redirect_stdout(StringIO()):
            exec(compile(f.read_text(), str(f), "exec"), scope)
    return scope


def reject(function, *args):
    try:
        function(*args)
    except ValueError:
        return
    raise AssertionError(f"expected rejection from {function.__name__}")


# Count every eligible person, including missing inputs. Verify separately sampled cases.
assert 2 / (2 + 1 + 2) == .4 and 2 / (2 + 1) == 2 / 3
assert 50 / (50 + 5 * 9500 / 950) == .5 and round(50 / 55, 2) == .91

# Independent oracle for date corrections, tied release times and withdrawal.
s = lab(4, "explore", "recipe_sql")
records = [("f", 1, 1, 7, 1), ("f", 3, 2, 9, 2), ("f", 3, 4, 8, 3),
           ("f", 3, 4, None, 4)]
for order in (records, records[::-1]):
    s["rows"] = order
    with sqlite3.connect(":memory:") as db:
        db.execute("CREATE TABLE facts(k,event,released,val,rev)")
        db.executemany("INSERT INTO facts VALUES (?,?,?,?,?)", order)
        for t, expected in enumerate([{}, {"f": 7}, {}, {"f": 9}, {}]):
            assert s["snapshot"](t) == dict(db.execute(s["sql"], {"t": t})) == expected

s = lab(7, "recipe_brier")
for invalid in [[(1, "X")], [(np.nan, "C")], [(-1, "D")]]:
    reject(list, s["estimate"](invalid))
score = s["contributions"]
np.testing.assert_allclose(s["terms"], [.04, .64, 0, .96, .06])
np.testing.assert_allclose(score(s["rows"][::-1], 3, .2), s["terms"][::-1])
np.testing.assert_allclose(score([(1, "R"), (2, "D"), (4, "R")], 3, .4),
                           [.36, .16, .16])
reject(score, [(1, "C")], 3, .2)
reject(score, s["rows"], 2, .2)
assert isclose(np.mean(score(s["rows"], 3, .5)), .25)
assert (18 / 90, 18 / 120, (18 + 30) / 120) == (.20, .15, .40)

s = lab(10)
for value in [-.1, 1.1, np.inf, -np.inf]:
    reject(s["combine"], np.array([[.4, value]]))
assert np.isnan(s["combine"](np.array([[np.nan, np.nan]]))[0])
assert 6 + 4 < 14 < 6 + 12
assert hypot(.8 / 2, .6 / 2) == .5
s = lab(12)
reject(s["pool"], s["h"], s["s"][:1])
reject(s["pool"], s["h"], np.array([np.nan, 1.]))
reject(s["pool"], np.empty((0, 2)), np.empty(0))
np.testing.assert_allclose(s["pool"](s["h"], s["s"] + 5000)[0], s["z"])

check = lab(13)["evidence"]
assert check("P", 6, "d2", 15, 26, "condition Z")  # True even under negation
for doc, quote in [("missing", "condition Z"), ("d2", None), ("d2", " ")]:
    assert not check("P", 6, doc, 15, 26, quote)
assert (60 / (60 + 10 + 5), 60 / 100, (10 + 15) / 100) == (.8, .6, .25)
s = lab(14)
for t in [0, -1, np.inf, np.nan]:
    reject(s["loss"], t)
reject(s["contrast"], np.ones((3, 2)), .1)
assert [round(-log(p), 3) for p in (.45, .9)] == [.799, .105]
assert lab(16)["reporting"](5, 92, 20, 480)[1] == 1.30
s = lab(17)
for period, expected in [(None, None), (3, ["B", "C"]), (4, ["C"]), (6, [])]:
    assert s["retrieve"](dict(s["case"], period=period), s["records"]) == expected
assert np.average([1, 0], weights=[1, 3]) == .25
s = lab(19, "explore")
assert s["exclusive_hits"]([4, 6], [8, 5], 6) == 2
assert isclose(40/50 * 35/40 * 28/35, .56)
assert (72*3 + 8*7) / 80 == 3.4 and (80*3 + 8*7 + 12*9) / 100 == 4.04

s = lab(23, "recipe_batch")
prefix = "s3://example/a/"
for left, right in [(prefix, prefix), (prefix, prefix+"nested/"),
                    (prefix+"nested/", prefix), (prefix, "output/")]:
    reject(s["transform_request"], "m", "j", left, right)
assert s["transform_request"]("m", "j", prefix, "s3://example/ab/")
s = lab(24, "recipe_job")
for digest in [None, 10, "sha256:", "sha256:" + "z"*64]:
    assert not s["release"](dict(s["record"], image=digest))
s = lab(25, "recipe_query")
reject(s["estimate"], s["stop"], s["start"], 12)
reject(s["estimate"], s["start"], s["stop"], 11)
assert s["job_config"]["query"]["maximumBytesBilled"] == "12884901888"
s = lab(26, "explore")
np.testing.assert_allclose([s["people"][0], s["centers"][0], s["without"][0]],
                           [.099, -.2, 10.8/99])
s = lab(27, "explore")
assert s["status"](1, 1, [-1], [1]) == "inspect clock"
assert s["status"](1, 1, [9], [2]) == "invalid outcome"
reject(s["reconcile"], ["A", "A"], ["A", "B"])
assert (85 - 22, 51 - 22, 51 - (22 + 30)) == (63, 29, -1)

# Exercises 30.3 and 30.6. A duplicate report changes the report mean only.
s = lab(30, "explore", "recipe_checks", "recipe_update")
extra = dict(s["rows"], R7=s["rows"]["R3"], R8=s["rows"]["R3"])
eligible, excluded, links = s["screen"](tuple(extra), extra)
assert eligible == s["trials"] and excluded == s["excluded"]
assert sum(s["rd"][t] for t in links.values()) == 0
swapped = s["Page"]("demo-v1", 6, 3, ("R4", "R5", "R9"))
ids = s["collect"]([s["first"], swapped])
reject(s["screen"], ids, s["rows"])
copied = s["rows"].copy()
copied["R9"] = copied.pop("R6")
assert s["screen"](ids, copied)[0] == s["trials"]
assert s["fingerprint"](copied) != s["fingerprint"](s["rows"])
print("Review calculations and regression cases passed.")
