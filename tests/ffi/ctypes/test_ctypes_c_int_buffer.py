# Learning focus: ctypes memory-compatible value handling
from ctypes import c_int


def test_ctypes_array_stores_c_compatible_ints():
    buf = (c_int * 3)(1, 2, 3)
    assert [buf[i] for i in range(3)] == [1, 2, 3]
