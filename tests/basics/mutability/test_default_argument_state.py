# Learning focus: mutable defaults and safe function APIs
def append_item(item: int, bucket: list[int] | None = None) -> list[int]:
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket


def test_default_list_is_not_shared_between_calls():
    assert append_item(1) == [1]
    assert append_item(2) == [2]


def test_explicit_list_is_mutated_by_design():
    target = [10]
    result = append_item(20, target)
    assert result is target
    assert target == [10, 20]
