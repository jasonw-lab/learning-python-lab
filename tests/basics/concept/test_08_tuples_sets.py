# Learning focus: タプルとセット

# =============================================================================
# 1. タプル（tuple）
# =============================================================================

def test_tuple_creation():
    """タプルの作成"""
    # リテラル
    t1 = (1, 2, 3)
    t2 = 1, 2, 3  # 括弧は省略可能

    # 1要素のタプル（カンマが必要）
    single = (1,)
    not_tuple = (1)  # これはただの整数

    # tuple()コンストラクタ
    t3 = tuple([1, 2, 3])

    assert t1 == t2
    assert isinstance(single, tuple)
    assert isinstance(not_tuple, int)


def test_tuple_immutability():
    """タプルは不変（immutable）"""
    t = (1, 2, 3)

    # 要素の変更は不可
    try:
        t[0] = 10
    except TypeError:
        pass
    else:
        raise AssertionError("Should raise TypeError")

    # ただし、要素が可変オブジェクトの場合は中身を変更可能
    t = ([1, 2], [3, 4])
    t[0].append(3)
    assert t[0] == [1, 2, 3]


def test_tuple_indexing_slicing():
    """インデックスとスライス"""
    t = (0, 1, 2, 3, 4)

    assert t[0] == 0
    assert t[-1] == 4
    assert t[1:3] == (1, 2)
    assert t[::-1] == (4, 3, 2, 1, 0)


def test_tuple_unpacking():
    """タプルのアンパック"""
    # 基本
    a, b, c = (1, 2, 3)
    assert (a, b, c) == (1, 2, 3)

    # 値の交換
    x, y = 10, 20
    x, y = y, x
    assert (x, y) == (20, 10)

    # *を使ったアンパック
    first, *rest = (1, 2, 3, 4, 5)
    assert first == 1
    assert rest == [2, 3, 4, 5]  # リストになる

    first, *middle, last = (1, 2, 3, 4, 5)
    assert middle == [2, 3, 4]


def test_tuple_methods():
    """タプルのメソッド"""
    t = (1, 2, 2, 3, 2)

    assert t.count(2) == 3
    assert t.index(3) == 3


def test_tuple_as_dict_key():
    """タプルは辞書のキーに使える"""
    coordinates = {
        (0, 0): "origin",
        (1, 0): "right",
        (0, 1): "up",
    }

    assert coordinates[(0, 0)] == "origin"


def test_namedtuple():
    """名前付きタプル"""
    from collections import namedtuple

    Point = namedtuple("Point", ["x", "y"])

    p = Point(3, 4)
    assert p.x == 3
    assert p.y == 4
    assert p[0] == 3

    # _asdict()でOrderedDictに変換
    d = p._asdict()
    assert d == {"x": 3, "y": 4}

    # _replace()で新しいタプルを作成
    p2 = p._replace(x=10)
    assert p2 == Point(10, 4)


# =============================================================================
# 2. セット（set）
# =============================================================================

def test_set_creation():
    """セットの作成"""
    # リテラル
    s1 = {1, 2, 3}

    # set()コンストラクタ
    s2 = set([1, 2, 2, 3, 3, 3])  # 重複は削除される

    # 空のセット（{}は空の辞書になる）
    empty = set()

    assert s1 == s2
    assert len(s2) == 3
    assert len(empty) == 0


def test_set_uniqueness():
    """セットの要素は一意"""
    s = {1, 1, 2, 2, 3, 3}
    assert s == {1, 2, 3}

    # リストから重複を削除
    numbers = [1, 2, 2, 3, 3, 3]
    unique = list(set(numbers))
    assert sorted(unique) == [1, 2, 3]


def test_set_membership():
    """メンバーシップテスト"""
    s = {1, 2, 3, 4, 5}

    assert 3 in s
    assert 10 not in s


def test_set_add_remove():
    """要素の追加と削除"""
    s = {1, 2, 3}

    # 追加
    s.add(4)
    assert s == {1, 2, 3, 4}

    # 削除（存在しないとKeyError）
    s.remove(2)
    assert s == {1, 3, 4}

    # discard（存在しなくてもエラーにならない）
    s.discard(10)
    assert s == {1, 3, 4}

    # pop（任意の要素を削除して返す）
    elem = s.pop()
    assert len(s) == 2


def test_set_operations():
    """集合演算"""
    a = {1, 2, 3, 4}
    b = {3, 4, 5, 6}

    # 和集合
    assert a | b == {1, 2, 3, 4, 5, 6}
    assert a.union(b) == {1, 2, 3, 4, 5, 6}

    # 積集合
    assert a & b == {3, 4}
    assert a.intersection(b) == {3, 4}

    # 差集合
    assert a - b == {1, 2}
    assert a.difference(b) == {1, 2}

    # 対称差（排他的論理和）
    assert a ^ b == {1, 2, 5, 6}
    assert a.symmetric_difference(b) == {1, 2, 5, 6}


def test_set_comparisons():
    """集合の比較"""
    a = {1, 2, 3}
    b = {1, 2, 3, 4, 5}

    # 部分集合
    assert a.issubset(b)
    assert a <= b
    assert a < b  # 真部分集合

    # 上位集合
    assert b.issuperset(a)
    assert b >= a

    # 共通要素なし
    c = {10, 20}
    assert a.isdisjoint(c)


def test_set_comprehension():
    """セット内包表記"""
    squares = {x**2 for x in range(5)}
    assert squares == {0, 1, 4, 9, 16}

    # 条件付き
    evens = {x for x in range(10) if x % 2 == 0}
    assert evens == {0, 2, 4, 6, 8}


def test_frozenset():
    """frozenset（不変セット）"""
    fs = frozenset([1, 2, 3])

    # 変更不可
    try:
        fs.add(4)
    except AttributeError:
        pass
    else:
        raise AssertionError("Should raise AttributeError")

    # 辞書のキーに使える
    d = {frozenset([1, 2]): "pair"}
    assert d[frozenset([1, 2])] == "pair"


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
