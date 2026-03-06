# Learning focus: thread pool behavior and ordering guarantees
from concurrent.futures import ThreadPoolExecutor


def square(x: int) -> int:
    return x * x


def test_thread_pool_map_preserves_input_order():
    with ThreadPoolExecutor(max_workers=2) as executor:
        results = list(executor.map(square, [1, 2, 3, 4]))
    assert results == [1, 4, 9, 16]
