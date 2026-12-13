# Produce an Azure ML command job template as a Python mapping.
def job_spec(asset, environment, compute):
    return {
        "type": "command", "code": ".",
        "command": ("python score.py --data ${{inputs.data}} "
                    "--out ${{outputs.result}}"),
        "compute": "azureml:" + compute,
        "environment": "azureml:" + environment,
        "inputs": {"data": {"type": "uri_folder",
                            "path": "azureml:" + asset,
                            "mode": "ro_mount"}},
        "outputs": {"result": {"type": "uri_folder", "mode": "upload"}},
        "identity": {"type": "managed"},
    }


spec = job_spec("cohort:8", "scoring:4", "demo-cluster")
assert spec["inputs"]["data"]["mode"] == "ro_mount"
assert spec["inputs"]["data"]["path"] == "azureml:" + record["asset"]
print(spec["command"])
