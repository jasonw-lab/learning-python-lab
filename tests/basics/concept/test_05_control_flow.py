# Learning focus: 条件分岐とループ

# =============================================================================
# 1. if文
# =============================================================================

def test_if_basic():
    """基本的なif文"""
    x = 10

    if x > 5:
        result = "large"
    elif x > 0:
        result = "small"
    else:
        result = "zero or negative"

    assert result == "large"


def test_ternary_operator():
    """三項演算子（条件式）"""
    x = 10
    result = "even" if x % 2 == 0 else "odd"
    assert result == "even"


def test_truthy_falsy():
    """Truthy/Falsy値での条件判定"""
    # Falsyな値: None, False, 0, 0.0, "", [], {}, set()
    if []:
        result = "truthy"
    else:
        result = "falsy"
    assert result == "falsy"

    if [1, 2, 3]:
        result = "truthy"
    assert result == "truthy"


def test_comparison_chaining():
    """比較演算子の連鎖"""
    x = 5

    # Pythonでは連鎖可能
    assert 0 < x < 10
    assert 1 <= x <= 5

    # 等価
    assert (0 < x and x < 10) == (0 < x < 10)


def test_logical_operators():
    """論理演算子"""
    a, b = True, False

    assert (a and b) is False
    assert (a or b) is True
    assert (not a) is False

    # 短絡評価
    # and: 最初のFalsyか最後の値を返す
    assert (1 and 2 and 3) == 3
    assert (1 and 0 and 3) == 0

    # or: 最初のTruthyか最後の値を返す
    assert (0 or "" or "default") == "default"
    assert (1 or 2 or 3) == 1


# =============================================================================
# 2. for文
# =============================================================================

def test_for_basic():
    """基本的なforループ"""
    result = []
    for i in range(5):
        result.append(i)
    assert result == [0, 1, 2, 3, 4]


def test_for_with_else():
    """for-else文"""
    # ループが正常に完了した場合にelseが実行される
    result = None
    for i in range(5):
        if i == 10:
            result = "found"
            break
    else:
        result = "not found"

    assert result == "not found"


def test_enumerate():
    """enumerate: インデックス付きループ"""
    fruits = ["apple", "banana", "cherry"]
    result = []

    for i, fruit in enumerate(fruits):
        result.append((i, fruit))

    assert result == [(0, "apple"), (1, "banana"), (2, "cherry")]

    # 開始インデックスを指定
    result = []
    for i, fruit in enumerate(fruits, start=1):
        result.append(i)
    assert result == [1, 2, 3]


def test_zip():
    """zip: 複数のイテラブルを同時にループ"""
    names = ["Alice", "Bob", "Charlie"]
    ages = [25, 30, 35]

    result = []
    for name, age in zip(names, ages):
        result.append(f"{name}: {age}")

    assert result == ["Alice: 25", "Bob: 30", "Charlie: 35"]


def test_range():
    """range関数"""
    # range(stop)
    assert list(range(5)) == [0, 1, 2, 3, 4]

    # range(start, stop)
    assert list(range(2, 5)) == [2, 3, 4]

    # range(start, stop, step)
    assert list(range(0, 10, 2)) == [0, 2, 4, 6, 8]

    # 逆順
    assert list(range(5, 0, -1)) == [5, 4, 3, 2, 1]


# =============================================================================
# 3. while文
# =============================================================================

def test_while_basic():
    """基本的なwhileループ"""
    result = []
    i = 0
    while i < 5:
        result.append(i)
        i += 1
    assert result == [0, 1, 2, 3, 4]


def test_while_else():
    """while-else文"""
    i = 0
    while i < 5:
        i += 1
    else:
        result = "completed"

    assert result == "completed"


# =============================================================================
# 4. break, continue, pass
# =============================================================================

def test_break():
    """breakでループを抜ける"""
    result = []
    for i in range(10):
        if i == 5:
            break
        result.append(i)
    assert result == [0, 1, 2, 3, 4]


def test_continue():
    """continueで次のイテレーションへ"""
    result = []
    for i in range(5):
        if i == 2:
            continue
        result.append(i)
    assert result == [0, 1, 3, 4]


def test_pass():
    """passは何もしない"""
    # 構文上何か必要だが何もしたくない場合
    for i in range(3):
        pass  # TODO: 後で実装

    assert True  # ループは正常に完了


# =============================================================================
# 5. match文（Python 3.10+）
# =============================================================================

def test_match_basic():
    """基本的なmatch文"""
    def http_status(code):
        match code:
            case 200:
                return "OK"
            case 404:
                return "Not Found"
            case 500:
                return "Internal Server Error"
            case _:
                return "Unknown"

    assert http_status(200) == "OK"
    assert http_status(404) == "Not Found"
    assert http_status(999) == "Unknown"


def test_match_with_guard():
    """ガード条件付きmatch"""
    def categorize_number(n):
        match n:
            case x if x < 0:
                return "negative"
            case 0:
                return "zero"
            case x if x > 0:
                return "positive"

    assert categorize_number(-5) == "negative"
    assert categorize_number(0) == "zero"
    assert categorize_number(10) == "positive"


def test_match_sequence():
    """シーケンスのパターンマッチ"""
    def analyze_list(lst):
        match lst:
            case []:
                return "empty"
            case [x]:
                return f"single: {x}"
            case [x, y]:
                return f"pair: {x}, {y}"
            case [x, *rest]:
                return f"head: {x}, rest: {rest}"

    assert analyze_list([]) == "empty"
    assert analyze_list([1]) == "single: 1"
    assert analyze_list([1, 2]) == "pair: 1, 2"
    assert analyze_list([1, 2, 3, 4]) == "head: 1, rest: [2, 3, 4]"


def test_match_mapping():
    """辞書のパターンマッチ"""
    def handle_response(response):
        match response:
            case {"status": "ok", "data": data}:
                return f"Success: {data}"
            case {"status": "error", "message": msg}:
                return f"Error: {msg}"
            case _:
                return "Unknown response"

    assert handle_response({"status": "ok", "data": [1, 2, 3]}) == "Success: [1, 2, 3]"
    assert handle_response({"status": "error", "message": "fail"}) == "Error: fail"


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
