# Learning focus: 関数の定義と使用

# =============================================================================
# 1. 基本的な関数定義
# =============================================================================

def test_basic_function():
    """基本的な関数"""
    def greet(name):
        return f"Hello, {name}!"

    assert greet("Alice") == "Hello, Alice!"


def test_multiple_return():
    """複数の値を返す"""
    def divide(a, b):
        quotient = a // b
        remainder = a % b
        return quotient, remainder  # タプルとして返す

    q, r = divide(10, 3)
    assert q == 3
    assert r == 1


def test_return_none():
    """戻り値がない場合はNone"""
    def do_nothing():
        pass

    result = do_nothing()
    assert result is None


# =============================================================================
# 2. 引数の種類
# =============================================================================

def test_default_arguments():
    """デフォルト引数"""
    def greet(name, greeting="Hello"):
        return f"{greeting}, {name}!"

    assert greet("Alice") == "Hello, Alice!"
    assert greet("Alice", "Hi") == "Hi, Alice!"


def test_keyword_arguments():
    """キーワード引数"""
    def create_user(name, age, city):
        return {"name": name, "age": age, "city": city}

    # 位置引数
    user1 = create_user("Alice", 30, "Tokyo")

    # キーワード引数
    user2 = create_user(name="Bob", city="Osaka", age=25)

    assert user1["name"] == "Alice"
    assert user2["city"] == "Osaka"


def test_args():
    """可変長位置引数 (*args)"""
    def sum_all(*numbers):
        return sum(numbers)

    assert sum_all(1, 2, 3) == 6
    assert sum_all(1, 2, 3, 4, 5) == 15
    assert sum_all() == 0


def test_kwargs():
    """可変長キーワード引数 (**kwargs)"""
    def print_info(**kwargs):
        return kwargs

    result = print_info(name="Alice", age=30, city="Tokyo")
    assert result == {"name": "Alice", "age": 30, "city": "Tokyo"}


def test_combined_args():
    """引数の組み合わせ"""
    def func(a, b, *args, c=10, **kwargs):
        return {
            "a": a,
            "b": b,
            "args": args,
            "c": c,
            "kwargs": kwargs,
        }

    result = func(1, 2, 3, 4, c=20, x=100, y=200)
    assert result["a"] == 1
    assert result["b"] == 2
    assert result["args"] == (3, 4)
    assert result["c"] == 20
    assert result["kwargs"] == {"x": 100, "y": 200}


def test_keyword_only():
    """キーワード専用引数"""
    # *の後の引数はキーワード専用
    def func(a, *, b, c):
        return a + b + c

    result = func(1, b=2, c=3)
    assert result == 6

    # func(1, 2, 3)  # TypeError


def test_positional_only():
    """位置専用引数（Python 3.8+）"""
    # /の前の引数は位置専用
    def func(a, b, /, c, d):
        return a + b + c + d

    result = func(1, 2, 3, d=4)
    assert result == 10

    # func(a=1, b=2, c=3, d=4)  # TypeError


# =============================================================================
# 3. ラムダ式
# =============================================================================

def test_lambda_basic():
    """基本的なラムダ式"""
    square = lambda x: x ** 2
    assert square(5) == 25

    add = lambda x, y: x + y
    assert add(3, 4) == 7


def test_lambda_with_builtin():
    """組み込み関数との組み合わせ"""
    numbers = [1, 2, 3, 4, 5]

    # map
    squared = list(map(lambda x: x ** 2, numbers))
    assert squared == [1, 4, 9, 16, 25]

    # filter
    evens = list(filter(lambda x: x % 2 == 0, numbers))
    assert evens == [2, 4]

    # sorted with key
    words = ["banana", "apple", "cherry"]
    sorted_by_len = sorted(words, key=lambda x: len(x))
    assert sorted_by_len == ["apple", "banana", "cherry"]


# =============================================================================
# 4. スコープ
# =============================================================================

def test_local_scope():
    """ローカルスコープ"""
    x = 10  # このテスト関数のローカル変数

    def inner():
        y = 20  # inner関数のローカル変数
        return y

    assert inner() == 20


def test_enclosing_scope():
    """エンクロージングスコープ（nonlocal）"""
    def outer():
        count = 0

        def inner():
            nonlocal count
            count += 1
            return count

        return inner

    counter = outer()
    assert counter() == 1
    assert counter() == 2
    assert counter() == 3


def test_global_scope():
    """グローバルスコープ"""
    global_var = 100

    def use_global():
        return global_var

    assert use_global() == 100


# =============================================================================
# 5. クロージャ
# =============================================================================

def test_closure():
    """クロージャ"""
    def make_multiplier(n):
        def multiplier(x):
            return x * n  # nはエンクロージングスコープから参照
        return multiplier

    double = make_multiplier(2)
    triple = make_multiplier(3)

    assert double(5) == 10
    assert triple(5) == 15


# =============================================================================
# 6. 高階関数
# =============================================================================

def test_function_as_argument():
    """関数を引数として渡す"""
    def apply_operation(x, y, operation):
        return operation(x, y)

    def add(a, b):
        return a + b

    def multiply(a, b):
        return a * b

    assert apply_operation(3, 4, add) == 7
    assert apply_operation(3, 4, multiply) == 12


def test_function_as_return():
    """関数を返す"""
    def make_power(n):
        def power(x):
            return x ** n
        return power

    square = make_power(2)
    cube = make_power(3)

    assert square(4) == 16
    assert cube(4) == 64


# =============================================================================
# 7. デコレータ
# =============================================================================

def test_decorator_basic():
    """基本的なデコレータ"""
    def uppercase(func):
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            return result.upper()
        return wrapper

    @uppercase
    def greet(name):
        return f"hello, {name}"

    assert greet("alice") == "HELLO, ALICE"


def test_decorator_with_args():
    """引数付きデコレータ"""
    def repeat(times):
        def decorator(func):
            def wrapper(*args, **kwargs):
                results = []
                for _ in range(times):
                    results.append(func(*args, **kwargs))
                return results
            return wrapper
        return decorator

    @repeat(3)
    def say_hello():
        return "hello"

    assert say_hello() == ["hello", "hello", "hello"]


def test_functools_wraps():
    """functools.wrapsでメタデータを保持"""
    from functools import wraps

    def my_decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        return wrapper

    @my_decorator
    def example_function():
        """This is a docstring."""
        pass

    assert example_function.__name__ == "example_function"
    assert example_function.__doc__ == "This is a docstring."


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
