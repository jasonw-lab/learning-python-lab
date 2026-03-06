# Learning focus: inference config validation boundaries
from dataclasses import dataclass
import pytest


@dataclass(frozen=True)
class InferenceConfig:
    batch_size: int
    timeout_sec: float

    def __post_init__(self):
        if self.batch_size <= 0:
            raise ValueError("batch_size must be positive")
        if self.timeout_sec <= 0:
            raise ValueError("timeout_sec must be positive")


def test_config_validation_success():
    cfg = InferenceConfig(batch_size=8, timeout_sec=1.5)
    assert cfg.batch_size == 8


def test_config_validation_failure():
    with pytest.raises(ValueError):
        InferenceConfig(batch_size=0, timeout_sec=1.5)
