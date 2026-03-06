# Learning focus: advanced collections usage patterns
from collections import Counter, ChainMap


def test_counter_supports_multiset_arithmetic():
    a = Counter("aab")
    b = Counter("bcc")
    assert a + b == Counter({"a": 2, "b": 2, "c": 2})


def test_chainmap_resolves_from_first_mapping():
    env = {"HOST": "prod", "PORT": "80"}
    local = {"PORT": "8080"}
    merged = ChainMap(local, env)
    assert merged["PORT"] == "8080"
    assert merged["HOST"] == "prod"
