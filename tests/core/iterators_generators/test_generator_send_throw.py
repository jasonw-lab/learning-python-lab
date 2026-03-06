# Learning focus: generator control with send/throw
import pytest


def accumulator():
    total = 0
    while True:
        value = yield total
        if value is None:
            continue
        total += value


def test_generator_send_advances_state():
    g = accumulator()
    assert next(g) == 0
    assert g.send(10) == 10
    assert g.send(5) == 15


def test_generator_throw_stops_iteration():
    g = accumulator()
    next(g)
    with pytest.raises(ValueError):
        g.throw(ValueError("stop"))
