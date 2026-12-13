# Reproduce point-in-time selection with SQL window functions.
import sqlite3

with sqlite3.connect(":memory:") as db:
    db.execute("CREATE TABLE facts(k, event, released, val, rev)")
    db.executemany("INSERT INTO facts VALUES (?,?,?,?,?)", rows)
    sql = """
    WITH visible AS (
      SELECT k, event, val, ROW_NUMBER() OVER (
        PARTITION BY k ORDER BY released DESC, rev DESC
      ) AS position
      FROM facts WHERE released <= :t
    )
    SELECT k, val FROM visible
    WHERE position = 1 AND event <= :t AND val IS NOT NULL
    """
    for t in range(11):
        assert dict(db.execute(sql, {"t": t})) == snapshot(t)
print("SQL agrees at all 11 cutoffs")
