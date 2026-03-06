# Learning focus: リスト操作

# =============================================================================
# 1. リストの作成
# =============================================================================

def test_list_creation():
    """リストの作成方法"""
    # リテラル
    nums = [1, 2, 3, 4, 5]
    mixed = [1, "two", 3.0, True]
    nested = [[1, 2], [3, 4]]
    empty = []

    assert len(nums) == 5
    assert len(empty) == 0


def test_list_from_iterable():
    """イテラブルからリスト作成"""
    from_string = list("abc")
    from_range = list(range(5))

    assert from_string == ["a", "b", "c"]
    assert from_range == [0, 1, 2, 3, 4]


# =============================================================================
# 2. インデックスとスライス
# =============================================================================

def test_list_indexing():
    """インデックスアクセス"""
    nums = [10, 20, 30, 40, 50]

    assert nums[0] == 10   # 先頭
    assert nums[-1] == 50  # 末尾
    assert nums[2] == 30

    # 変更
    nums[0] = 100
    assert nums[0] == 100


def test_list_slicing():
    """スライス"""
    nums = [0, 1, 2, 3, 4, 5]

    assert nums[1:4] == [1, 2, 3]
    assert nums[:3] == [0, 1, 2]
    assert nums[3:] == [3, 4, 5]
    assert nums[::2] == [0, 2, 4]
    assert nums[::-1] == [5, 4, 3, 2, 1, 0]

    # スライスで代入
    nums[1:3] = [10, 20, 30]
    assert nums == [0, 10, 20, 30, 3, 4, 5]


# =============================================================================
# 3. リストメソッド
# =============================================================================

def test_append_extend():
    """要素の追加"""
    nums = [1, 2, 3]

    # append: 1要素追加
    nums.append(4)
    assert nums == [1, 2, 3, 4]

    # extend: イテラブルの要素を追加
    nums.extend([5, 6])
    assert nums == [1, 2, 3, 4, 5, 6]

    # +演算子（新しいリストを作成）
    new_list = nums + [7, 8]
    assert new_list == [1, 2, 3, 4, 5, 6, 7, 8]


def test_insert():
    """指定位置に挿入"""
    nums = [1, 2, 4, 5]
    nums.insert(2, 3)  # インデックス2に3を挿入
    assert nums == [1, 2, 3, 4, 5]


def test_remove_pop():
    """要素の削除"""
    nums = [1, 2, 3, 2, 4]

    # remove: 値で削除（最初の一致のみ）
    nums.remove(2)
    assert nums == [1, 3, 2, 4]

    # pop: インデックスで削除して返す
    popped = nums.pop(1)
    assert popped == 3
    assert nums == [1, 2, 4]

    # pop(): 末尾を削除
    last = nums.pop()
    assert last == 4


def test_clear():
    """全要素削除"""
    nums = [1, 2, 3]
    nums.clear()
    assert nums == []


def test_index_count():
    """検索とカウント"""
    nums = [1, 2, 3, 2, 4, 2]

    assert nums.index(3) == 2      # 最初の出現位置
    assert nums.count(2) == 3      # 出現回数
    assert 3 in nums               # 存在確認


def test_sort_reverse():
    """ソートと反転"""
    nums = [3, 1, 4, 1, 5, 9, 2, 6]

    # sort: インプレース
    nums.sort()
    assert nums == [1, 1, 2, 3, 4, 5, 6, 9]

    nums.sort(reverse=True)
    assert nums == [9, 6, 5, 4, 3, 2, 1, 1]

    # reverse: インプレース反転
    nums = [1, 2, 3]
    nums.reverse()
    assert nums == [3, 2, 1]


def test_sorted_builtin():
    """sorted()は新しいリストを返す"""
    original = [3, 1, 2]
    sorted_list = sorted(original)

    assert sorted_list == [1, 2, 3]
    assert original == [3, 1, 2]  # 元のリストは変わらない


# =============================================================================
# 4. リスト内包表記
# =============================================================================

def test_list_comprehension_basic():
    """基本的なリスト内包表記"""
    squares = [x**2 for x in range(5)]
    assert squares == [0, 1, 4, 9, 16]


def test_list_comprehension_condition():
    """条件付きリスト内包表記"""
    evens = [x for x in range(10) if x % 2 == 0]
    assert evens == [0, 2, 4, 6, 8]


def test_list_comprehension_nested():
    """ネストしたリスト内包表記"""
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    flattened = [x for row in matrix for x in row]
    assert flattened == [1, 2, 3, 4, 5, 6, 7, 8, 9]


def test_list_comprehension_expression():
    """式を含むリスト内包表記"""
    words = ["hello", "world", "python"]
    upper_words = [w.upper() for w in words]
    assert upper_words == ["HELLO", "WORLD", "PYTHON"]


# =============================================================================
# 5. リストのコピー
# =============================================================================

def test_shallow_copy():
    """浅いコピー"""
    original = [1, 2, [3, 4]]

    # 浅いコピーの方法
    copy1 = original.copy()
    copy2 = original[:]
    copy3 = list(original)

    # トップレベルは別オブジェクト
    assert copy1 is not original

    # ネストしたオブジェクトは共有
    original[2][0] = 99
    assert copy1[2][0] == 99


def test_deep_copy():
    """深いコピー"""
    import copy
    original = [1, 2, [3, 4]]

    deep = copy.deepcopy(original)
    original[2][0] = 99

    assert deep[2][0] == 3  # 影響を受けない


# =============================================================================
# 6. リストの便利な操作
# =============================================================================

def test_list_unpacking():
    """アンパック"""
    nums = [1, 2, 3]
    a, b, c = nums
    assert (a, b, c) == (1, 2, 3)

    # 残りを取得
    first, *rest = [1, 2, 3, 4, 5]
    assert first == 1
    assert rest == [2, 3, 4, 5]

    first, *middle, last = [1, 2, 3, 4, 5]
    assert middle == [2, 3, 4]


def test_enumerate():
    """インデックス付きイテレーション"""
    fruits = ["apple", "banana", "cherry"]
    result = [(i, f) for i, f in enumerate(fruits)]
    assert result == [(0, "apple"), (1, "banana"), (2, "cherry")]


def test_zip_lists():
    """リストの結合"""
    names = ["Alice", "Bob"]
    ages = [25, 30]

    combined = list(zip(names, ages))
    assert combined == [("Alice", 25), ("Bob", 30)]


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
