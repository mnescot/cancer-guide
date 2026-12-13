# Prepare a parameterized BigQuery REST jobs.insert dry-run body offline.
sql = """SELECT episode_id, COUNT(*) AS observed
FROM `example-project.curated.events`
WHERE release_date >= @start AND release_date < @stop
GROUP BY episode_id"""
params = [{"name": k, "parameterType": {"type": "DATE"},
           "parameterValue": {"value": v.isoformat()}}
          for k, v in [("start", start), ("stop", stop)]]
job_config = {"dryRun": True, "query": {
    "useLegacySql": False, "query": sql, "parameterMode": "NAMED",
    "queryParameters": params, "maximumBytesBilled": str(12 * 1024**3)}}
request = {"configuration": job_config}
assert request["configuration"]["dryRun"] is True
assert all("@" + p["name"] in sql for p in params)
print(sql)
