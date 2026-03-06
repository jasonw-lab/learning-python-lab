# Learning focus: 変数とデータ型の基礎

# =============================================================================
# 1. 基本データ型
# =============================================================================

# 整数 (int)
age = 25
negative = -10
big_number = 1_000_000  # アンダースコアで区切り可能

# 浮動小数点数 (float)
price = 19.99
scientific = 1.5e3  # 1500.0

# 文字列 (str)
name = "Python"
multiline = """複数行の
文字列"""

# 真偽値 (bool)
is_active = True
is_empty = False

# None型
result = None


def test_type_checking():
    """type()で型を確認"""
    assert type(age) is int
    assert type(price) is float
    assert type(name) is str
    assert type(is_active) is bool
    assert type(result) is type(None)


def test_isinstance_checking():
    """isinstance()で型判定（継承も考慮）"""
    assert isinstance(age, int)
    assert isinstance(True, int)  # boolはintのサブクラス
    assert isinstance(price, (int, float))  # 複数型をタプルで指定


# =============================================================================
# 2. 型変換
# =============================================================================

def test_type_conversion():
    """明示的な型変換"""
    # 文字列 -> 数値
    assert int("42") == 42
    assert float("3.14") == 3.14

    # 数値 -> 文字列
    assert str(100) == "100"
    assert str(3.14) == "3.14"

    # 数値間の変換
    assert int(3.9) == 3  # 切り捨て
    assert float(5) == 5.0


def test_bool_conversion():
    """bool変換（Truthyness）"""
    # Falsy values
    assert bool(0) is False
    assert bool(0.0) is False
    assert bool("") is False
    assert bool([]) is False
    assert bool({}) is False
    assert bool(None) is False

    # Truthy values
    assert bool(1) is True
    assert bool(-1) is True
    assert bool("hello") is True
    assert bool([1, 2]) is True


# =============================================================================
# 3. 数値演算
# =============================================================================

def test_arithmetic_operators():
    """算術演算子"""
    assert 10 + 3 == 13   # 加算
    assert 10 - 3 == 7    # 減算
    assert 10 * 3 == 30   # 乗算
    assert 10 / 3 == 10/3 # 除算（float）
    assert 10 // 3 == 3   # 整数除算
    assert 10 % 3 == 1    # 剰余
    assert 10 ** 3 == 1000  # べき乗


def test_augmented_assignment():
    """複合代入演算子"""
    x = 10
    x += 5   # x = x + 5
    assert x == 15

    x *= 2   # x = x * 2
    assert x == 30


# =============================================================================
# 4. 変数の代入と参照
# =============================================================================

def test_multiple_assignment():
    """多重代入"""
    a, b, c = 1, 2, 3
    assert (a, b, c) == (1, 2, 3)

    # 値の交換
    a, b = b, a
    assert (a, b) == (2, 1)


def test_variable_identity():
    """変数の同一性（id）"""
    a = [1, 2, 3]
    b = a          # 同じオブジェクトを参照
    c = [1, 2, 3]  # 別のオブジェクト

    assert a is b      # 同一オブジェクト
    assert a is not c  # 異なるオブジェクト
    assert a == c      # 値は等しい


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
