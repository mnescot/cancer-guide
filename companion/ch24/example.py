# Offline release gate for a fictional batch job.
record = dict(asset="cohort:8", schema="v3", approved=True,
              image="sha256:" + "a" * 64, rollback="risk:6")


def release(x):
    import re
    return (x.get("asset") == "cohort:8"
            and x.get("schema") == "v3"
            and x.get("approved") is True
            and isinstance(x.get("image"), str)
            and bool(re.fullmatch("sha256:[0-9a-f]{64}",
                                  x.get("image", "")))
            and x.get("rollback") == "risk:6")


print(release(record))
assert not release(dict(record, schema="v2"))
assert not release(dict(record, approved="true"))
