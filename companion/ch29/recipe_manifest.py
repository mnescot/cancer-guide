# A provenance manifest: enough to tell whether two results share an origin.
import hashlib
import json
import platform

import scipy


def analysis(values, seed):
    """A bootstrap interval for a mean; the seed is part of the method."""
    boot = np.random.default_rng(seed)
    means = [boot.choice(values, len(values)).mean() for _ in range(500)]
    return [round(float(v), 4) for v in np.percentile(means, [2.5, 97.5])]


def digest(obj):
    return hashlib.sha256(obj).hexdigest()[:12]


def manifest(values, seed):
    return {
        "input": digest(np.ascontiguousarray(values).tobytes()),
        "code": digest(analysis.__code__.co_code),    # compiled body
        "parameters": {"seed": seed},
        "environment": {"python": platform.python_version(),
                        "numpy": np.__version__, "scipy": scipy.__version__},
        "result": analysis(values, seed),
    }


data = rng.normal(1.0, 2.0, 80)
first = manifest(data, seed=7)
again = manifest(data, seed=7)
print(json.dumps({k: first[k] for k in ["input", "code", "parameters",
                                        "result"]}, indent=1))
print("re-run reproduces the result:", first == again)

edited = data.copy()
edited[0] += 0.001                        # one value changed upstream
changed = manifest(edited, seed=7)
other_seed = manifest(data, seed=8)
print("after a silent data edit, input digest matches:",
      changed["input"] == first["input"])
print("with another seed, result matches:",
      other_seed["result"] == first["result"])
assert first == again
assert changed["input"] != first["input"]
assert other_seed["code"] == first["code"]
assert other_seed["result"] != first["result"]
