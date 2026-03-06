# Learning focus: model forward-pass tensor shape contract
import pytest

torch = pytest.importorskip("torch")


class TinyLinear(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.layer = torch.nn.Linear(4, 2)

    def forward(self, x):
        return self.layer(x)


def test_torch_module_forward_shape():
    model = TinyLinear()
    x = torch.randn(3, 4)
    y = model(x)
    assert tuple(y.shape) == (3, 2)
