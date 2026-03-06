# Learning focus: repository pattern and domain errors
from dataclasses import dataclass
import pytest


@dataclass(frozen=True)
class User:
    id: str
    name: str


class UserRepository:
    def __init__(self):
        self._items: dict[str, User] = {}

    def save(self, user: User) -> None:
        self._items[user.id] = user

    def get(self, user_id: str) -> User:
        try:
            return self._items[user_id]
        except KeyError as e:
            raise LookupError(f"user not found: {user_id}") from e


def test_repository_save_and_get():
    repo = UserRepository()
    user = User(id="u1", name="alice")
    repo.save(user)
    assert repo.get("u1") == user


def test_repository_get_raises_domain_error_when_missing():
    repo = UserRepository()
    with pytest.raises(LookupError):
        repo.get("missing")
