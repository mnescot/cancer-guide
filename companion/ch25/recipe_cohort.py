# Join fan-out, current revisions and a cohort fingerprint, in SQLite.
import hashlib
import json
import random
import sqlite3

rng = random.Random(25)
db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE episode (episode_id TEXT PRIMARY KEY);
CREATE TABLE lab (episode_id TEXT, value REAL);
CREATE TABLE med (episode_id TEXT, drug TEXT);
CREATE TABLE fact (fact_id TEXT, revision INT, withdrawn INT, value REAL);
""")
ids = [f"E{i:05}" for i in range(12_000)]
db.executemany("INSERT INTO episode VALUES (?)", [(i,) for i in ids])
db.executemany("INSERT INTO lab VALUES (?, ?)",
               [(i, rng.randint(1, 9)) for i in ids for _ in range(4)])
db.executemany("INSERT INTO med VALUES (?, ?)",
               [(i, f"drug-{k}") for i in ids for k in range(3)])

# 1. Joining two child tables to the parent multiplies their rows.
fan_out = db.execute("""SELECT COUNT(*) FROM episode
    JOIN lab USING (episode_id) JOIN med USING (episode_id)""").fetchone()[0]
naive = """SELECT COUNT(*), SUM(n_meds), SUM(lab_total), AVG(lab_mean) FROM (
    SELECT episode_id, COUNT(drug) AS n_meds, SUM(value) AS lab_total,
           AVG(value) AS lab_mean
    FROM episode JOIN lab USING (episode_id) JOIN med USING (episode_id)
    GROUP BY episode_id)"""
sound = """WITH labs AS (SELECT episode_id, SUM(value) AS lab_total,
                            AVG(value) AS lab_mean
                     FROM lab GROUP BY episode_id),
     meds AS (SELECT episode_id, COUNT(*) AS n_meds
              FROM med GROUP BY episode_id)
SELECT COUNT(*), SUM(n_meds), SUM(lab_total), AVG(lab_mean)
FROM episode JOIN labs USING (episode_id) JOIN meds USING (episode_id)"""
print("rows after the double join:", fan_out)
for name, query in [("naive", naive), ("sound", sound)]:
    keys, meds, lab_total, lab_mean = db.execute(query).fetchone()
    print(f"{name}: {keys} keys, {meds} medication rows, "
          f"lab total {lab_total:.0f}, mean lab {lab_mean:.3f}")
assert fan_out == 12_000 * 4 * 3 == 144_000

# 2. Pick the current revision of each fact, THEN drop withdrawn facts.
db.executemany("INSERT INTO fact VALUES (?, ?, ?, ?)", [
    ("f1", 1, 0, 7.0), ("f1", 2, 0, 9.0),        # corrected: keep 9.0
    ("f2", 1, 0, 5.0), ("f2", 2, 1, None),       # withdrawn: keep nothing
    ("f3", 1, 0, 4.0)])
current = db.execute("""SELECT fact_id, value FROM (
    SELECT *, ROW_NUMBER() OVER (
        PARTITION BY fact_id ORDER BY revision DESC) AS newest FROM fact)
    WHERE newest = 1 AND withdrawn = 0 ORDER BY fact_id""").fetchall()
print("current facts:", current)
assert current == [("f1", 9.0), ("f3", 4.0)]


# 3. A fingerprint that changes when the people change, not only the count.
def fingerprint(sql, params, snapshot, keys):
    members = hashlib.sha256("\n".join(sorted(keys)).encode()).hexdigest()
    return dict(sql=hashlib.sha256(sql.encode()).hexdigest()[:12],
                params=json.dumps(params, sort_keys=True),
                snapshot=snapshot, n=len(keys), members=members[:12])


cohort = ids[:500]
swapped = ids[10:510]                        # ten people out, ten others in
before = fingerprint(sound, {"stop": "2025-01-05"}, "snap-0412", cohort)
after = fingerprint(sound, {"stop": "2025-01-05"}, "snap-0412", swapped)
print(before["n"], after["n"], before["members"], after["members"])
assert before["n"] == after["n"] and before["members"] != after["members"]
