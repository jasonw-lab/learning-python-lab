# Learning focus: descriptor protocol and managed attributes
class NonNegative:
    def __set_name__(self, owner, name):
        # Store managed attribute values under a private instance key.
        self.storage_name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.storage_name)

    def __set__(self, instance, value):
        # Centralized validation on every assignment to the managed field.
        if value < 0:
            raise ValueError("value must be non-negative")
        setattr(instance, self.storage_name, value)


class Stock:
    quantity = NonNegative()

    def __init__(self, quantity: int):
        self.quantity = quantity


def test_descriptor_validates_assignment():
    # The descriptor intercepts both __init__ and later assignments.
    s = Stock(10)
    s.quantity = 3
    assert s.quantity == 3


def test_descriptor_rejects_negative_assignment():
    # Negative values should fail consistently at assignment time.
    s = Stock(1)
    try:
        s.quantity = -1
    except ValueError as e:
        assert "non-negative" in str(e)
    else:
        raise AssertionError("ValueError was not raised")
