# Optional: validate request shapes against the installed AWS SDK, offline.
# Nothing is sent and no credentials are read. Skips if boto3 is absent.
try:
    import botocore.session
    from botocore.validate import validate_parameters
except ImportError:
    botocore = None
    print("boto3/botocore not installed: skipping SDK validation")

reserve = dict(                                  # DynamoDB PutItem
    TableName="work-ledger",
    Item={"work_id": {"S": "0f3a"}, "state": {"S": "leased"},
          "lease_token": {"N": "1"}, "expires": {"N": "1767225900"}},
    ConditionExpression="attribute_not_exists(work_id)")
commit = dict(                                   # DynamoDB UpdateItem
    TableName="work-ledger", Key={"work_id": {"S": "0f3a"}},
    UpdateExpression="SET #s = :done, result_uri = :uri",
    ConditionExpression="#s = :leased AND lease_token = :token",
    ExpressionAttributeNames={"#s": "state"},
    ExpressionAttributeValues={
        ":done": {"S": "done"}, ":leased": {"S": "leased"},
        ":token": {"N": "6"},
        ":uri": {"S": "s3://example-out/attempt/006/manifest.json"}})
create_only = dict(                              # S3 PutObject
    Bucket="example-out", Key="releases/2025-01-05/manifest.json",
    Body=b"{}", ServerSideEncryption="aws:kms",
    SSEKMSKeyId="alias/example-research", IfNoneMatch="*")
array_job = dict(                                # AWS Batch SubmitJob
    jobName="synthetic-run-001", jobQueue="overnight-scoring",
    jobDefinition="scorer:4", arrayProperties={"size": 20},
    retryStrategy={"attempts": 3},
    timeout={"attemptDurationSeconds": 900})

checks = [("dynamodb", "PutItem", reserve),
          ("dynamodb", "UpdateItem", commit),
          ("s3", "PutObject", create_only),
          ("batch", "SubmitJob", array_job),
          ("sagemaker", "CreateTransformJob", request)]
if botocore is not None:
    session = botocore.session.get_session()
    for service, operation, params in checks:
        shape = session.get_service_model(service).operation_model(
            operation).input_shape
        validate_parameters(params, shape)       # raises on a bad shape
        print(f"valid {service}.{operation}")
