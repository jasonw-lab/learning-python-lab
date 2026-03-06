# Learning focus: frozen/slots dataclass constraints
from dataclasses import dataclass
import pytest


@dataclass(frozen=True, slots=True)
class User:
    id: int
    name: str


def test_frozen_dataclass_prevents_mutation():
    user = User(id=1, name="alice")
    with pytest.raises(AttributeError):
        user.name = "bob"


def test_slots_prevents_dynamic_attributes():
    user = User(id=1, name="alice")
    with pytest.raises(AttributeError):
        user.email = "a@example.com"
