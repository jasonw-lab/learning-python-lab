# Learning focus: vectorized numeric inference
import pytest

np = pytest.importorskip("numpy")


def predict(x, w, b):
    return x @ w + b


def test_vectorized_linear_prediction_shape_and_values():
    x = np.array([[1.0, 2.0], [3.0, 4.0]])
    w = np.array([0.5, 1.0])
    b = 0.1

    y = predict(x, w, b)
    assert y.shape == (2,)
    assert np.allclose(y, np.array([2.6, 5.6]))
