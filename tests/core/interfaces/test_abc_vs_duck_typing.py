# Learning focus: ABC and duck typing trade-offs
from abc import ABC, abstractmethod


class Repository(ABC):
    @abstractmethod
    def get(self, key: str) -> str:
        raise NotImplementedError


class DictRepo(Repository):
    def __init__(self, data: dict[str, str]):
        self.data = data

    def get(self, key: str) -> str:
        return self.data[key]


class DuckRepo:
    def __init__(self, data: dict[str, str]):
        self.data = data

    def get(self, key: str) -> str:
        return self.data[key]


def consume(repo) -> str:
    return repo.get("k")


def test_abc_implementation_is_accepted():
    assert consume(DictRepo({"k": "v"})) == "v"


def test_duck_typed_object_also_works():
    assert consume(DuckRepo({"k": "duck"})) == "duck"
