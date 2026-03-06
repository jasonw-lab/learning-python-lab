# Learning focus: optional cffi integration guard
import pytest


def test_cffi_import_or_skip():
    cffi = pytest.importorskip("cffi")
    ffi = cffi.FFI()
    assert ffi is not None
