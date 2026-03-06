# Learning focus: ファイル入出力

import tempfile
import os
from pathlib import Path

# =============================================================================
# 1. 基本的なファイル操作
# =============================================================================

def test_open_read_write():
    """基本的な読み書き"""
    with tempfile.TemporaryDirectory() as tmpdir:
        filepath = Path(tmpdir) / "test.txt"

        # 書き込み
        with open(filepath, "w") as f:
            f.write("Hello, World!\n")
            f.write("Second line\n")

        # 読み込み
        with open(filepath, "r") as f:
            content = f.read()

        assert content == "Hello, World!\nSecond line\n"


def test_read_methods():
    """様々な読み込みメソッド"""
    with tempfile.TemporaryDirectory() as tmpdir:
        filepath = Path(tmpdir) / "test.txt"
        filepath.write_text("line1\nline2\nline3\n")

        # read(): 全体を読み込み
        with open(filepath) as f:
            all_content = f.read()
        assert all_content == "line1\nline2\nline3\n"

        # readline(): 1行ずつ
        with open(filepath) as f:
            first_line = f.readline()
            second_line = f.readline()
        assert first_line == "line1\n"
        assert second_line == "line2\n"

        # readlines(): リストとして
        with open(filepath) as f:
            lines = f.readlines()
        assert lines == ["line1\n", "line2\n", "line3\n"]


def test_file_iteration():
    """ファイルのイテレーション"""
    with tempfile.TemporaryDirectory() as tmpdir:
        filepath = Path(tmpdir) / "test.txt"
        filepath.write_text("line1\nline2\nline3\n")

        # ファイルオブジェクトは直接イテレート可能
        lines = []
        with open(filepath) as f:
            for line in f:
                lines.append(line.strip())

        assert lines == ["line1", "line2", "line3"]


def test_write_methods():
    """様々な書き込みメソッド"""
    with tempfile.TemporaryDirectory() as tmpdir:
        filepath = Path(tmpdir) / "test.txt"

        # write(): 文字列を書き込み
        with open(filepath, "w") as f:
            f.write("hello")
        assert filepath.read_text() == "hello"

        # writelines(): イテラブルを書き込み（改行は自動追加されない）
        with open(filepath, "w") as f:
            f.writelines(["line1\n", "line2\n", "line3\n"])
        assert filepath.read_text() == "line1\nline2\nline3\n"


# =============================================================================
# 2. ファイルモード
# =============================================================================

def test_file_modes():
    """ファイルモード"""
    with tempfile.TemporaryDirectory() as tmpdir:
        filepath = Path(tmpdir) / "test.txt"

        # 'w': 書き込み（上書き）
        with open(filepath, "w") as f:
            f.write("original")

        # 'a': 追記
        with open(filepath, "a") as f:
            f.write("\nappended")
        assert filepath.read_text() == "original\nappended"

        # 'x': 排他的作成（ファイルが存在するとエラー）
        new_file = Path(tmpdir) / "new.txt"
        with open(new_file, "x") as f:
            f.write("new content")

        try:
            with open(new_file, "x") as f:
                pass
        except FileExistsError:
            pass


def test_binary_mode():
    """バイナリモード"""
    with tempfile.TemporaryDirectory() as tmpdir:
        filepath = Path(tmpdir) / "binary.bin"

        # バイナリ書き込み
        data = bytes([0, 1, 2, 255])
        with open(filepath, "wb") as f:
            f.write(data)

        # バイナリ読み込み
        with open(filepath, "rb") as f:
            read_data = f.read()

        assert read_data == data


# =============================================================================
# 3. エンコーディング
# =============================================================================

def test_encoding():
    """エンコーディング指定"""
    with tempfile.TemporaryDirectory() as tmpdir:
        filepath = Path(tmpdir) / "test.txt"

        # UTF-8で書き込み
        with open(filepath, "w", encoding="utf-8") as f:
            f.write("こんにちは")

        # UTF-8で読み込み
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        assert content == "こんにちは"


# =============================================================================
# 4. コンテキストマネージャ
# =============================================================================

def test_context_manager():
    """withステートメント（コンテキストマネージャ）"""
    with tempfile.TemporaryDirectory() as tmpdir:
        filepath = Path(tmpdir) / "test.txt"

        # withを使うと自動でcloseされる
        with open(filepath, "w") as f:
            f.write("content")
            # ブロックを抜けると自動でf.close()

        # 複数ファイルを同時に開く
        file1 = Path(tmpdir) / "file1.txt"
        file2 = Path(tmpdir) / "file2.txt"
        file1.write_text("source")

        with open(file1) as src, open(file2, "w") as dst:
            dst.write(src.read())

        assert file2.read_text() == "source"


# =============================================================================
# 5. pathlib（モダンなファイルパス操作）
# =============================================================================

def test_pathlib_basics():
    """pathlibの基本"""
    p = Path("/home/user/documents/file.txt")

    assert p.name == "file.txt"
    assert p.stem == "file"
    assert p.suffix == ".txt"
    assert p.parent == Path("/home/user/documents")
    assert p.parts == ("/", "home", "user", "documents", "file.txt")


def test_pathlib_operations():
    """pathlibの操作"""
    with tempfile.TemporaryDirectory() as tmpdir:
        base = Path(tmpdir)

        # パス結合
        filepath = base / "subdir" / "file.txt"

        # ディレクトリ作成
        filepath.parent.mkdir(parents=True, exist_ok=True)

        # 存在確認
        assert filepath.parent.exists()
        assert not filepath.exists()

        # 書き込みと読み込み
        filepath.write_text("hello")
        assert filepath.read_text() == "hello"

        # ファイル情報
        assert filepath.is_file()
        assert not filepath.is_dir()


def test_pathlib_glob():
    """pathlibのglob"""
    with tempfile.TemporaryDirectory() as tmpdir:
        base = Path(tmpdir)

        # テストファイルを作成
        (base / "file1.txt").write_text("")
        (base / "file2.txt").write_text("")
        (base / "file3.py").write_text("")

        # glob
        txt_files = list(base.glob("*.txt"))
        assert len(txt_files) == 2

        # 再帰的glob
        subdir = base / "subdir"
        subdir.mkdir()
        (subdir / "nested.txt").write_text("")

        all_txt = list(base.rglob("*.txt"))
        assert len(all_txt) == 3


# =============================================================================
# 6. JSON操作
# =============================================================================

def test_json_read_write():
    """JSONの読み書き"""
    import json

    with tempfile.TemporaryDirectory() as tmpdir:
        filepath = Path(tmpdir) / "data.json"

        data = {"name": "Alice", "age": 30, "cities": ["Tokyo", "Osaka"]}

        # JSON書き込み
        with open(filepath, "w") as f:
            json.dump(data, f, indent=2)

        # JSON読み込み
        with open(filepath) as f:
            loaded = json.load(f)

        assert loaded == data


def test_json_string():
    """JSON文字列変換"""
    import json

    data = {"key": "value", "number": 42}

    # オブジェクト→JSON文字列
    json_str = json.dumps(data)
    assert json_str == '{"key": "value", "number": 42}'

    # JSON文字列→オブジェクト
    parsed = json.loads(json_str)
    assert parsed == data


# =============================================================================
# 7. CSV操作
# =============================================================================

def test_csv_read_write():
    """CSVの読み書き"""
    import csv

    with tempfile.TemporaryDirectory() as tmpdir:
        filepath = Path(tmpdir) / "data.csv"

        # 書き込み
        rows = [
            ["name", "age", "city"],
            ["Alice", "30", "Tokyo"],
            ["Bob", "25", "Osaka"],
        ]
        with open(filepath, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(rows)

        # 読み込み
        with open(filepath, newline="") as f:
            reader = csv.reader(f)
            loaded_rows = list(reader)

        assert loaded_rows == rows


def test_csv_dictreader():
    """DictReader/DictWriter"""
    import csv

    with tempfile.TemporaryDirectory() as tmpdir:
        filepath = Path(tmpdir) / "data.csv"

        # DictWriter
        fieldnames = ["name", "age"]
        rows = [
            {"name": "Alice", "age": 30},
            {"name": "Bob", "age": 25},
        ]
        with open(filepath, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

        # DictReader
        with open(filepath, newline="") as f:
            reader = csv.DictReader(f)
            loaded = list(reader)

        assert loaded[0]["name"] == "Alice"
        assert loaded[1]["age"] == "25"


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
