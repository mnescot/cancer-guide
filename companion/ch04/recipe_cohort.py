# Build a cohort with an index time, then compare three ways to attach a lab.
import math
import random
import sqlite3

random.seed(4)
INDEX = 32                    # 08:00 on day 1, in hours from midnight, day 0
people, labs = [], []
for pid in range(600):
    frailty = random.gauss(0, 1)
    discharged = random.randint(INDEX - 24, INDEX - 1)
    risk = 1 / (1 + math.exp(1.5 - 1.2 * frailty))
    returns = random.random() < risk
    visit = discharged + random.randint(1, 190) if returns else None
    people.append((pid, discharged, visit))
    # A neutrophil count drawn shortly before discharge, released 1-12 h later.
    if random.random() < 0.9:
        drawn = discharged - random.randint(1, 6)
        labs.append((pid, drawn, drawn + random.randint(1, 12),
                     round(4 - frailty + random.gauss(0, 1), 2)))
    # People who return have blood drawn at the visit: after the index time.
    if visit is not None and visit > INDEX:
        labs.append((pid, visit, visit + 1, round(random.gauss(1.5, .5), 2)))

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE discharge(person, discharged, visit)")
db.execute("CREATE TABLE lab(person, collected, released, value)")
db.executemany("INSERT INTO discharge VALUES (?,?,?)", people)
db.executemany("INSERT INTO lab VALUES (?,?,?,?)", labs)

# One row per eligible person, whether or not any lab can be attached.
cohort_sql = """
WITH cohort AS (
  SELECT person,
         visit IS NOT NULL AND visit <= :index + 168 AS label
  FROM discharge
  WHERE discharged >= :index - 24 AND discharged < :index
    AND (visit IS NULL OR visit > :index)      -- not already back in hospital
), ranked AS (
  SELECT c.person, c.label, l.value, ROW_NUMBER() OVER (
           PARTITION BY c.person ORDER BY l.collected DESC) AS position
  FROM cohort AS c
  LEFT JOIN lab AS l ON l.person = c.person AND {rule}
)
SELECT person, label, value FROM ranked WHERE position = 1
"""
rules = {"final state": "1 = 1",
         "event time": "l.collected <= :index",
         "release time": "l.released <= :index"}


def auc(pairs):
    """Probability that a random event has a lower count than a non-event."""
    pos = [v for y, v in pairs if y]
    neg = [v for y, v in pairs if not y]
    wins = sum((p < q) + 0.5 * (p == q) for p in pos for q in neg)
    return wins / (len(pos) * len(neg))


n_discharged = db.execute("SELECT COUNT(*) FROM discharge").fetchone()[0]
result = {}
for name, rule in rules.items():
    query = cohort_sql.format(rule=rule)
    table = db.execute(query, {"index": INDEX}).fetchall()
    scored = [(y, v) for _, y, v in table if v is not None]
    result[name] = len(table), len(scored), round(auc(scored), 3)
    print(f"{name:12} cohort={len(table)} with a value={len(scored)} "
          f"AUC={result[name][2]}")
print("discharged:", n_discharged, " excluded as already readmitted:",
      n_discharged - result["release time"][0])
# The cohort is the same under every rule; only the attached evidence moves.
assert len({r[0] for r in result.values()}) == 1
assert result["final state"][2] > result["release time"][2] + 0.1
assert result["event time"][1] > result["release time"][1]
