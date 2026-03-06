# Learning focus: context manager resource teardown order
from contextlib import ExitStack


def test_exitstack_unwinds_in_lifo_order():
    events: list[str] = []

    with ExitStack() as stack:
        stack.callback(events.append, "first")
        stack.callback(events.append, "second")

    assert events == ["second", "first"]
