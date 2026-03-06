# Learning focus: pathlib and deterministic file I/O
import json
from pathlib import Path


def write_json(path: Path, payload: dict[str, int]) -> None:
    path.write_text(json.dumps(payload), encoding="utf-8")


def read_json(path: Path) -> dict[str, int]:
    return json.loads(path.read_text(encoding="utf-8"))


def test_json_roundtrip(tmp_path: Path):
    target = tmp_path / "sample.json"
    payload = {"a": 1, "b": 2}

    write_json(target, payload)
    assert read_json(target) == payload
