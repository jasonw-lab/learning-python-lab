# Learning focus: 辞書操作

# =============================================================================
# 1. 辞書の作成
# =============================================================================

def test_dict_creation():
    """辞書の作成方法"""
    # リテラル
    person = {"name": "Alice", "age": 30}

    # dict()コンストラクタ
    person2 = dict(name="Bob", age=25)

    # タプルのリストから
    items = [("a", 1), ("b", 2)]
    d = dict(items)

    assert person["name"] == "Alice"
    assert d == {"a": 1, "b": 2}


def test_dict_fromkeys():
    """同じ値で初期化"""
    keys = ["a", "b", "c"]
    d = dict.fromkeys(keys, 0)
    assert d == {"a": 0, "b": 0, "c": 0}


# =============================================================================
# 2. 要素のアクセス
# =============================================================================

def test_dict_access():
    """要素へのアクセス"""
    d = {"name": "Alice", "age": 30}

    # []でアクセス（キーがないとKeyError）
    assert d["name"] == "Alice"

    # get()でアクセス（キーがなくてもエラーにならない）
    assert d.get("name") == "Alice"
    assert d.get("email") is None
    assert d.get("email", "default@example.com") == "default@example.com"


def test_dict_membership():
    """キーの存在確認"""
    d = {"name": "Alice", "age": 30}

    assert "name" in d
    assert "email" not in d


# =============================================================================
# 3. 要素の追加・更新・削除
# =============================================================================

def test_dict_update():
    """要素の追加と更新"""
    d = {"a": 1}

    # 単一要素
    d["b"] = 2
    assert d == {"a": 1, "b": 2}

    # 既存キーの更新
    d["a"] = 10
    assert d["a"] == 10

    # update()で複数要素
    d.update({"c": 3, "d": 4})
    assert d == {"a": 10, "b": 2, "c": 3, "d": 4}

    # update()でキーワード引数
    d.update(e=5)
    assert d["e"] == 5


def test_dict_delete():
    """要素の削除"""
    d = {"a": 1, "b": 2, "c": 3}

    # del
    del d["a"]
    assert "a" not in d

    # pop(): 値を返しながら削除
    value = d.pop("b")
    assert value == 2
    assert "b" not in d

    # pop(): デフォルト値
    value = d.pop("x", "default")
    assert value == "default"

    # popitem(): 最後の要素を削除して返す
    d = {"a": 1, "b": 2}
    key, value = d.popitem()
    assert len(d) == 1


def test_dict_clear():
    """全要素削除"""
    d = {"a": 1, "b": 2}
    d.clear()
    assert d == {}


# =============================================================================
# 4. 辞書のイテレーション
# =============================================================================

def test_dict_iteration():
    """辞書のイテレーション"""
    d = {"a": 1, "b": 2, "c": 3}

    # キーをイテレート（デフォルト）
    keys = [k for k in d]
    assert keys == ["a", "b", "c"]

    # keys()
    assert list(d.keys()) == ["a", "b", "c"]

    # values()
    assert list(d.values()) == [1, 2, 3]

    # items()
    assert list(d.items()) == [("a", 1), ("b", 2), ("c", 3)]


def test_dict_comprehension():
    """辞書内包表記"""
    # 基本
    squares = {x: x**2 for x in range(5)}
    assert squares == {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

    # 条件付き
    evens = {x: x**2 for x in range(10) if x % 2 == 0}
    assert evens == {0: 0, 2: 4, 4: 16, 6: 36, 8: 64}

    # キーと値を入れ替え
    original = {"a": 1, "b": 2}
    swapped = {v: k for k, v in original.items()}
    assert swapped == {1: "a", 2: "b"}


# =============================================================================
# 5. 辞書の便利なメソッド
# =============================================================================

def test_setdefault():
    """setdefault: キーがなければ追加"""
    d = {"a": 1}

    # キーが存在する場合は既存値を返す
    result = d.setdefault("a", 100)
    assert result == 1
    assert d["a"] == 1

    # キーが存在しない場合は追加して返す
    result = d.setdefault("b", 2)
    assert result == 2
    assert d["b"] == 2


def test_defaultdict():
    """collections.defaultdict"""
    from collections import defaultdict

    # 存在しないキーにアクセスするとデフォルト値が自動生成
    word_count = defaultdict(int)
    for word in ["apple", "banana", "apple"]:
        word_count[word] += 1

    assert word_count["apple"] == 2
    assert word_count["banana"] == 1

    # リストのデフォルト値
    groups = defaultdict(list)
    groups["fruits"].append("apple")
    groups["fruits"].append("banana")
    assert groups["fruits"] == ["apple", "banana"]


# =============================================================================
# 6. 辞書のマージ（Python 3.9+）
# =============================================================================

def test_dict_merge():
    """辞書のマージ"""
    d1 = {"a": 1, "b": 2}
    d2 = {"b": 3, "c": 4}

    # | 演算子（新しい辞書を作成）
    merged = d1 | d2
    assert merged == {"a": 1, "b": 3, "c": 4}

    # |= 演算子（インプレース更新）
    d1 |= d2
    assert d1 == {"a": 1, "b": 3, "c": 4}


# =============================================================================
# 7. ネストした辞書
# =============================================================================

def test_nested_dict():
    """ネストした辞書"""
    users = {
        "user1": {"name": "Alice", "age": 30},
        "user2": {"name": "Bob", "age": 25},
    }

    assert users["user1"]["name"] == "Alice"

    # get()のチェーン
    email = users.get("user1", {}).get("email", "no email")
    assert email == "no email"


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
