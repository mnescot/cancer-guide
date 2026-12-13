# Assemble a SageMaker Batch Transform request offline for review.
def transform_request(model_name, job_name, input_prefix, output_prefix):
    # Contract uses canonical, slash-terminated S3 prefixes.
    for path in (input_prefix, output_prefix):
        if not (path.startswith("s3://") and path.endswith("/")):
            raise ValueError("use canonical S3 prefixes")
    if (input_prefix.startswith(output_prefix)
            or output_prefix.startswith(input_prefix)):
        raise ValueError("isolate inputs and outputs")
    return dict(
        TransformJobName=job_name, ModelName=model_name,
        TransformInput=dict(
            DataSource=dict(S3DataSource=dict(
                S3DataType="S3Prefix", S3Uri=input_prefix)),
            ContentType="text/csv", SplitType="Line"),
        TransformOutput=dict(S3OutputPath=output_prefix, AssembleWith="Line"),
        TransformResources=dict(InstanceType="ml.m5.large", InstanceCount=1))


request = transform_request("reviewed-model", "synthetic-run-001",
                            "s3://example-in/frozen/001/",
                            "s3://example-out/attempt/001/")
assert request["TransformInput"]["SplitType"] == "Line"
print(request["TransformResources"])
