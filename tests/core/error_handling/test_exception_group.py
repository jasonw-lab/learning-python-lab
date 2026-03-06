# Learning focus: ExceptionGroup handling strategy
import pytest


def raise_group() -> None:
    raise ExceptionGroup(
        "batch failed",
        [ValueError("bad id"), RuntimeError("network")],
    )


def test_exception_group_can_be_partially_handled():
    with pytest.raises(ExceptionGroup) as exc_info:
        try:
            raise_group()
        except* ValueError as e:
            assert len(e.exceptions) == 1

    remaining = exc_info.value
    assert len(remaining.exceptions) == 1
    assert isinstance(remaining.exceptions[0], RuntimeError)
