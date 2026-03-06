# Learning focus: 文字列操作

# =============================================================================
# 1. 文字列の作成
# =============================================================================

def test_string_creation():
    """文字列の作成方法"""
    single = 'シングルクォート'
    double = "ダブルクォート"
    triple = """複数行
    文字列"""

    assert single == "シングルクォート"
    assert "複数行" in triple


def test_raw_string():
    """raw文字列（エスケープ無効）"""
    normal = "C:\\Users\\name"
    raw = r"C:\Users\name"

    assert normal == raw


def test_f_string():
    """f-string（フォーマット済み文字列）"""
    name = "Python"
    version = 3.11

    result = f"{name} {version}"
    assert result == "Python 3.11"

    # 式の埋め込み
    assert f"{2 + 3}" == "5"
    assert f"{name.upper()}" == "PYTHON"

    # フォーマット指定
    pi = 3.14159
    assert f"{pi:.2f}" == "3.14"
    assert f"{42:05d}" == "00042"


# =============================================================================
# 2. 文字列のインデックスとスライス
# =============================================================================

def test_string_indexing():
    """インデックスアクセス"""
    s = "Python"

    assert s[0] == "P"   # 先頭
    assert s[-1] == "n"  # 末尾
    assert s[2] == "t"


def test_string_slicing():
    """スライス"""
    s = "Python"

    assert s[0:3] == "Pyt"   # 0から2まで
    assert s[:3] == "Pyt"    # 先頭から2まで
    assert s[3:] == "hon"    # 3から末尾まで
    assert s[::2] == "Pto"   # 2つおき
    assert s[::-1] == "nohtyP"  # 逆順


# =============================================================================
# 3. 文字列メソッド
# =============================================================================

def test_case_methods():
    """大文字・小文字変換"""
    s = "Hello World"

    assert s.upper() == "HELLO WORLD"
    assert s.lower() == "hello world"
    assert s.title() == "Hello World"
    assert s.capitalize() == "Hello world"
    assert s.swapcase() == "hELLO wORLD"


def test_search_methods():
    """検索メソッド"""
    s = "hello world"

    assert s.find("world") == 6
    assert s.find("xyz") == -1  # 見つからない場合
    assert s.index("world") == 6
    assert s.count("l") == 3
    assert s.startswith("hello")
    assert s.endswith("world")
    assert "world" in s


def test_strip_methods():
    """空白除去"""
    s = "  hello  "

    assert s.strip() == "hello"
    assert s.lstrip() == "hello  "
    assert s.rstrip() == "  hello"

    # 特定文字の除去
    assert "###hello###".strip("#") == "hello"


def test_replace_method():
    """置換"""
    s = "hello world"

    assert s.replace("world", "Python") == "hello Python"
    assert s.replace("l", "L", 1) == "heLlo world"  # 最初の1つだけ


def test_split_join():
    """分割と結合"""
    s = "a,b,c,d"

    # split
    assert s.split(",") == ["a", "b", "c", "d"]
    assert "hello world".split() == ["hello", "world"]
    assert "a,b,c".split(",", 1) == ["a", "b,c"]  # 最大分割数

    # join
    assert ",".join(["a", "b", "c"]) == "a,b,c"
    assert " ".join(["hello", "world"]) == "hello world"


def test_check_methods():
    """文字列チェック"""
    assert "123".isdigit()
    assert "abc".isalpha()
    assert "abc123".isalnum()
    assert "   ".isspace()
    assert "Hello".istitle()
    assert "HELLO".isupper()
    assert "hello".islower()


# =============================================================================
# 4. 文字列フォーマット
# =============================================================================

def test_format_method():
    """format()メソッド"""
    # 位置引数
    assert "{} {}".format("hello", "world") == "hello world"

    # インデックス指定
    assert "{1} {0}".format("world", "hello") == "hello world"

    # キーワード引数
    assert "{name} is {age}".format(name="Bob", age=30) == "Bob is 30"


def test_format_spec():
    """フォーマット仕様"""
    # 幅指定
    assert f"{'hi':10}" == "hi        "   # 左寄せ（デフォルト）
    assert f"{'hi':>10}" == "        hi"  # 右寄せ
    assert f"{'hi':^10}" == "    hi    "  # 中央寄せ

    # 数値フォーマット
    assert f"{42:05d}" == "00042"         # ゼロ埋め
    assert f"{1234567:,}" == "1,234,567"  # カンマ区切り
    assert f"{0.5:.0%}" == "50%"          # パーセント


# =============================================================================
# 5. 文字列の不変性
# =============================================================================

def test_string_immutability():
    """文字列は不変（immutable）"""
    s = "hello"

    # 文字列を直接変更はできない
    # s[0] = "H"  # TypeError

    # 新しい文字列を作成する
    new_s = "H" + s[1:]
    assert new_s == "Hello"
    assert s == "hello"  # 元の文字列は変わらない


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
