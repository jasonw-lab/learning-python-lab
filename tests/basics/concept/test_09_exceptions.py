# Learning focus: 例外処理

# =============================================================================
# 1. 基本的な例外処理
# =============================================================================

def test_try_except_basic():
    """基本的なtry-except"""
    def safe_divide(a, b):
        try:
            return a / b
        except ZeroDivisionError:
            return None

    assert safe_divide(10, 2) == 5.0
    assert safe_divide(10, 0) is None


def test_multiple_exceptions():
    """複数の例外をキャッチ"""
    def convert_to_int(value):
        try:
            return int(value)
        except (ValueError, TypeError):
            return 0

    assert convert_to_int("42") == 42
    assert convert_to_int("abc") == 0
    assert convert_to_int(None) == 0


def test_exception_as_variable():
    """例外オブジェクトを変数に"""
    def parse_number(s):
        try:
            return int(s)
        except ValueError as e:
            return str(e)

    result = parse_number("abc")
    assert "invalid literal" in result


# =============================================================================
# 2. try-except-else-finally
# =============================================================================

def test_else_clause():
    """else句（例外が発生しなかった場合に実行）"""
    def divide_with_log(a, b):
        result = []
        try:
            value = a / b
        except ZeroDivisionError:
            result.append("error")
        else:
            result.append("success")
            result.append(value)
        return result

    assert divide_with_log(10, 2) == ["success", 5.0]
    assert divide_with_log(10, 0) == ["error"]


def test_finally_clause():
    """finally句（必ず実行される）"""
    def process_with_cleanup():
        resource_released = False
        try:
            result = 10 / 2
            return result
        finally:
            resource_released = True
        return resource_released  # ここには到達しない

    # finallyはreturnの前に実行される
    assert process_with_cleanup() == 5.0


def test_finally_always_runs():
    """finallyは例外があっても実行される"""
    cleanup_done = []

    def risky_operation():
        try:
            raise ValueError("error")
        finally:
            cleanup_done.append("cleaned")

    try:
        risky_operation()
    except ValueError:
        pass

    assert cleanup_done == ["cleaned"]


# =============================================================================
# 3. 例外の送出
# =============================================================================

def test_raise_exception():
    """例外を送出"""
    def validate_age(age):
        if age < 0:
            raise ValueError("Age cannot be negative")
        return age

    try:
        validate_age(-5)
    except ValueError as e:
        assert str(e) == "Age cannot be negative"
    else:
        raise AssertionError("Should have raised ValueError")


def test_reraise():
    """例外の再送出"""
    def process():
        try:
            raise ValueError("original")
        except ValueError:
            # ログを取るなどしてから再送出
            raise

    try:
        process()
    except ValueError as e:
        assert str(e) == "original"


def test_exception_chaining():
    """例外のチェーン"""
    def low_level():
        raise OSError("file not found")

    def high_level():
        try:
            low_level()
        except OSError as e:
            raise RuntimeError("operation failed") from e

    try:
        high_level()
    except RuntimeError as e:
        assert str(e) == "operation failed"
        assert isinstance(e.__cause__, OSError)


# =============================================================================
# 4. カスタム例外
# =============================================================================

def test_custom_exception():
    """カスタム例外クラス"""
    class ValidationError(Exception):
        def __init__(self, field, message):
            self.field = field
            self.message = message
            super().__init__(f"{field}: {message}")

    def validate_email(email):
        if "@" not in email:
            raise ValidationError("email", "must contain @")
        return email

    try:
        validate_email("invalid")
    except ValidationError as e:
        assert e.field == "email"
        assert "must contain @" in e.message


def test_exception_hierarchy():
    """例外の階層構造"""
    class AppError(Exception):
        pass

    class DatabaseError(AppError):
        pass

    class ConnectionError(DatabaseError):
        pass

    def cause_error():
        raise ConnectionError("cannot connect")

    # 親クラスでキャッチ可能
    try:
        cause_error()
    except AppError:
        caught = True

    assert caught


# =============================================================================
# 5. 組み込み例外
# =============================================================================

def test_common_exceptions():
    """よく使う組み込み例外"""
    # ValueError
    try:
        int("abc")
    except ValueError:
        pass

    # TypeError
    try:
        "hello" + 5
    except TypeError:
        pass

    # KeyError
    try:
        d = {}
        _ = d["key"]
    except KeyError:
        pass

    # IndexError
    try:
        lst = [1, 2, 3]
        _ = lst[10]
    except IndexError:
        pass

    # AttributeError
    try:
        None.foo
    except AttributeError:
        pass

    # FileNotFoundError
    try:
        open("nonexistent_file.txt")
    except FileNotFoundError:
        pass


def test_assert_raises():
    """pytestでの例外テスト"""
    import pytest

    def divide(a, b):
        if b == 0:
            raise ZeroDivisionError("cannot divide by zero")
        return a / b

    with pytest.raises(ZeroDivisionError) as exc_info:
        divide(1, 0)

    assert "cannot divide by zero" in str(exc_info.value)


# =============================================================================
# 6. 例外の良いプラクティス
# =============================================================================

def test_specific_exception():
    """具体的な例外をキャッチする"""
    # 悪い例: except Exception（広すぎる）
    # 良い例: 具体的な例外
    def parse_config(data):
        try:
            return int(data["port"])
        except KeyError:
            return 8080
        except ValueError:
            return 8080

    assert parse_config({"port": "3000"}) == 3000
    assert parse_config({}) == 8080
    assert parse_config({"port": "invalid"}) == 8080


def test_eafp_style():
    """EAFP（Easier to Ask Forgiveness than Permission）"""
    # Pythonでは、事前チェックより try-except を好む

    def get_value_lbyl(d, key):
        """LBYL（Look Before You Leap）スタイル - 非Pythonic"""
        if key in d:
            return d[key]
        return None

    def get_value_eafp(d, key):
        """EAFPスタイル - Pythonic"""
        try:
            return d[key]
        except KeyError:
            return None

    d = {"a": 1}
    assert get_value_eafp(d, "a") == 1
    assert get_value_eafp(d, "b") is None


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
