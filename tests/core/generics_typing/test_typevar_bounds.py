# Learning focus: TypeVar bounds and generic contracts
from typing import TypeVar


class SupportsLen:
    def __len__(self) -> int:
        raise NotImplementedError


T = TypeVar("T", bound=SupportsLen)


def longest(a: T, b: T) -> T:
    return a if len(a) >= len(b) else b


class Box(SupportsLen):
    def __init__(self, size: int):
        self.size = size

    def __len__(self) -> int:
        return self.size


def test_bound_typevar_keeps_return_type_semantics():
    small = Box(1)
    big = Box(10)
    assert longest(small, big) is big
