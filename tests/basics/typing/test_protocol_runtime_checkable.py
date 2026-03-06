# Learning focus: Protocol-based structural typing at runtime
from typing import Protocol, runtime_checkable


@runtime_checkable
class SupportsClose(Protocol):
    def close(self) -> None: ...


class FileLike:
    def __init__(self):
        self.closed = False

    def close(self) -> None:
        self.closed = True


class NoClose:
    pass


def test_runtime_checkable_protocol_accepts_structural_match():
    obj = FileLike()
    assert isinstance(obj, SupportsClose)


def test_runtime_checkable_protocol_rejects_non_matching_object():
    assert not isinstance(NoClose(), SupportsClose)
