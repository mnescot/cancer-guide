for key in record:
    assert not release({k: v for k, v in record.items() if k != key})
assert release(dict(record, image="sha256:" + "b"*64))
print("format alone cannot authenticate a build")
