# Assemble a SageMaker Batch Transform request offline for review.
def transform_request(model_name, job_name, input_prefix, output_prefix):
    if input_prefix.rstrip("/") == output_prefix.rstrip("/"):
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
