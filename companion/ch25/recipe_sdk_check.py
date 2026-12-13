# Optional: rebuild the dry-run configuration with the BigQuery client
# library, offline. No client is created and nothing is sent. Skips if
# google-cloud-bigquery is absent.
try:
    from google.cloud import bigquery
except ImportError:
    bigquery = None
    print("google-cloud-bigquery not installed: skipping SDK validation")

if bigquery is not None:
    config = bigquery.QueryJobConfig(
        dry_run=True, use_legacy_sql=False,
        maximum_bytes_billed=12 * 1024**3,
        query_parameters=[
            bigquery.ScalarQueryParameter("start", "DATE", start),
            bigquery.ScalarQueryParameter("stop", "DATE", stop)])
    built = config.to_api_repr()
    # The library must produce the same REST fields as the reviewed body.
    assert built["dryRun"] is job_config["dryRun"]
    for field in ("useLegacySql", "parameterMode", "maximumBytesBilled",
                  "queryParameters"):
        assert built["query"][field] == job_config["query"][field], field

    table = bigquery.Table("example-project.curated.events", schema=[
        bigquery.SchemaField("episode_id", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("release_date", "DATE", mode="REQUIRED")])
    table.time_partitioning = bigquery.TimePartitioning(
        type_=bigquery.TimePartitioningType.DAY, field="release_date")
    table.clustering_fields = ["episode_id"]
    table.require_partition_filter = True
    print("client library agrees with the REST body;",
          table.to_api_repr()["timePartitioning"])
