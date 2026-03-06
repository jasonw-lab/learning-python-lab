# Learning focus: pipeline step composition order
def run_pipeline(data, steps):
    out = data
    for step in steps:
        out = step(out)
    return out


def test_pipeline_composes_steps_in_order():
    steps = [
        lambda x: x + 1,
        lambda x: x * 2,
        lambda x: x - 3,
    ]
    assert run_pipeline(5, steps) == 9
