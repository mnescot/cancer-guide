# Optional: build the same job with the Azure ML SDK v2, offline.
# Nothing is submitted and no credential is requested. Skips if the
# azure-ai-ml package is absent.
try:
    from azure.ai.ml import Input, Output, command
    from azure.ai.ml.entities import ManagedIdentityConfiguration
except ImportError:
    command = None
    print("azure-ai-ml not installed: skipping SDK validation")

if command is not None:
    job = command(
        code=".",                                  # folder holding score.py
        command=spec["command"],
        inputs={"data": Input(type="uri_folder", path="azureml:cohort:8",
                              mode="ro_mount")},
        outputs={"result": Output(type="uri_folder", mode="upload")},
        environment="azureml:scoring:4",
        compute="demo-cluster",
        identity=ManagedIdentityConfiguration(),
        experiment_name="overnight-release")
    # The SDK object and the reviewed mapping must describe the same job.
    assert job.command == spec["command"]
    assert job.environment == spec["environment"]
    assert job.inputs["data"].mode == spec["inputs"]["data"]["mode"]
    assert job.inputs["data"].path == spec["inputs"]["data"]["path"]
    assert job.outputs["result"].mode == spec["outputs"]["result"]["mode"]
    print("SDK job matches the reviewed mapping:", job.type)
