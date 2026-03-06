# Learning focus: クラスとオブジェクト指向

# =============================================================================
# 1. 基本的なクラス定義
# =============================================================================

def test_basic_class():
    """基本的なクラス"""
    class Person:
        def __init__(self, name, age):
            self.name = name
            self.age = age

        def greet(self):
            return f"Hello, I'm {self.name}"

    p = Person("Alice", 30)
    assert p.name == "Alice"
    assert p.age == 30
    assert p.greet() == "Hello, I'm Alice"


def test_class_attributes():
    """クラス属性 vs インスタンス属性"""
    class Counter:
        count = 0  # クラス属性（全インスタンスで共有）

        def __init__(self, name):
            self.name = name  # インスタンス属性
            Counter.count += 1

    c1 = Counter("first")
    c2 = Counter("second")

    assert Counter.count == 2
    assert c1.count == 2
    assert c1.name == "first"
    assert c2.name == "second"


# =============================================================================
# 2. 特殊メソッド（マジックメソッド）
# =============================================================================

def test_str_repr():
    """__str__と__repr__"""
    class Point:
        def __init__(self, x, y):
            self.x = x
            self.y = y

        def __str__(self):
            return f"Point({self.x}, {self.y})"

        def __repr__(self):
            return f"Point(x={self.x}, y={self.y})"

    p = Point(3, 4)
    assert str(p) == "Point(3, 4)"
    assert repr(p) == "Point(x=3, y=4)"


def test_eq_hash():
    """__eq__と__hash__"""
    class Point:
        def __init__(self, x, y):
            self.x = x
            self.y = y

        def __eq__(self, other):
            if not isinstance(other, Point):
                return NotImplemented
            return self.x == other.x and self.y == other.y

        def __hash__(self):
            return hash((self.x, self.y))

    p1 = Point(1, 2)
    p2 = Point(1, 2)
    p3 = Point(3, 4)

    assert p1 == p2
    assert p1 != p3
    assert hash(p1) == hash(p2)

    # 辞書のキーやsetに使える
    point_set = {p1, p2, p3}
    assert len(point_set) == 2


def test_comparison_operators():
    """比較演算子"""
    class Temperature:
        def __init__(self, celsius):
            self.celsius = celsius

        def __lt__(self, other):
            return self.celsius < other.celsius

        def __le__(self, other):
            return self.celsius <= other.celsius

        def __gt__(self, other):
            return self.celsius > other.celsius

        def __ge__(self, other):
            return self.celsius >= other.celsius

    t1 = Temperature(20)
    t2 = Temperature(30)

    assert t1 < t2
    assert t2 > t1
    assert t1 <= Temperature(20)


def test_arithmetic_operators():
    """算術演算子"""
    class Vector:
        def __init__(self, x, y):
            self.x = x
            self.y = y

        def __add__(self, other):
            return Vector(self.x + other.x, self.y + other.y)

        def __sub__(self, other):
            return Vector(self.x - other.x, self.y - other.y)

        def __mul__(self, scalar):
            return Vector(self.x * scalar, self.y * scalar)

        def __eq__(self, other):
            return self.x == other.x and self.y == other.y

    v1 = Vector(1, 2)
    v2 = Vector(3, 4)

    assert v1 + v2 == Vector(4, 6)
    assert v2 - v1 == Vector(2, 2)
    assert v1 * 3 == Vector(3, 6)


def test_len_getitem():
    """__len__と__getitem__"""
    class Deck:
        def __init__(self):
            self.cards = ["A", "2", "3", "4", "5"]

        def __len__(self):
            return len(self.cards)

        def __getitem__(self, index):
            return self.cards[index]

    deck = Deck()
    assert len(deck) == 5
    assert deck[0] == "A"
    assert deck[-1] == "5"
    assert deck[1:3] == ["2", "3"]


# =============================================================================
# 3. 継承
# =============================================================================

def test_inheritance_basic():
    """基本的な継承"""
    class Animal:
        def __init__(self, name):
            self.name = name

        def speak(self):
            return "..."

    class Dog(Animal):
        def speak(self):
            return "Woof!"

    class Cat(Animal):
        def speak(self):
            return "Meow!"

    dog = Dog("Buddy")
    cat = Cat("Whiskers")

    assert dog.name == "Buddy"
    assert dog.speak() == "Woof!"
    assert cat.speak() == "Meow!"


def test_super():
    """super()で親クラスのメソッドを呼ぶ"""
    class Animal:
        def __init__(self, name):
            self.name = name

    class Dog(Animal):
        def __init__(self, name, breed):
            super().__init__(name)
            self.breed = breed

    dog = Dog("Buddy", "Labrador")
    assert dog.name == "Buddy"
    assert dog.breed == "Labrador"


def test_isinstance_issubclass():
    """isinstance と issubclass"""
    class Animal:
        pass

    class Dog(Animal):
        pass

    dog = Dog()

    assert isinstance(dog, Dog)
    assert isinstance(dog, Animal)
    assert issubclass(Dog, Animal)
    assert not issubclass(Animal, Dog)


# =============================================================================
# 4. プロパティ
# =============================================================================

def test_property_decorator():
    """@propertyデコレータ"""
    class Circle:
        def __init__(self, radius):
            self._radius = radius

        @property
        def radius(self):
            return self._radius

        @radius.setter
        def radius(self, value):
            if value < 0:
                raise ValueError("Radius must be positive")
            self._radius = value

        @property
        def area(self):
            import math
            return math.pi * self._radius ** 2

    c = Circle(5)
    assert c.radius == 5

    c.radius = 10
    assert c.radius == 10

    # areaは読み取り専用
    import math
    assert c.area == math.pi * 100


# =============================================================================
# 5. クラスメソッドと静的メソッド
# =============================================================================

def test_classmethod():
    """@classmethodデコレータ"""
    class Date:
        def __init__(self, year, month, day):
            self.year = year
            self.month = month
            self.day = day

        @classmethod
        def from_string(cls, date_string):
            year, month, day = map(int, date_string.split("-"))
            return cls(year, month, day)

    d = Date.from_string("2024-03-15")
    assert d.year == 2024
    assert d.month == 3
    assert d.day == 15


def test_staticmethod():
    """@staticmethodデコレータ"""
    class MathUtils:
        @staticmethod
        def add(x, y):
            return x + y

        @staticmethod
        def is_even(n):
            return n % 2 == 0

    assert MathUtils.add(3, 4) == 7
    assert MathUtils.is_even(4)
    assert not MathUtils.is_even(3)


# =============================================================================
# 6. データクラス
# =============================================================================

def test_dataclass():
    """dataclassデコレータ"""
    from dataclasses import dataclass

    @dataclass
    class Point:
        x: float
        y: float

        def distance_from_origin(self):
            return (self.x ** 2 + self.y ** 2) ** 0.5

    p1 = Point(3.0, 4.0)
    p2 = Point(3.0, 4.0)

    # 自動生成された__init__, __repr__, __eq__
    assert p1 == p2
    assert "Point(x=3.0, y=4.0)" in repr(p1)
    assert p1.distance_from_origin() == 5.0


def test_dataclass_with_defaults():
    """デフォルト値付きdataclass"""
    from dataclasses import dataclass, field

    @dataclass
    class Person:
        name: str
        age: int = 0
        tags: list = field(default_factory=list)

    p = Person("Alice")
    assert p.age == 0
    assert p.tags == []

    p.tags.append("developer")
    assert p.tags == ["developer"]


# =============================================================================
# 7. 抽象基底クラス
# =============================================================================

def test_abc():
    """抽象基底クラス"""
    from abc import ABC, abstractmethod

    class Shape(ABC):
        @abstractmethod
        def area(self):
            pass

        @abstractmethod
        def perimeter(self):
            pass

    class Rectangle(Shape):
        def __init__(self, width, height):
            self.width = width
            self.height = height

        def area(self):
            return self.width * self.height

        def perimeter(self):
            return 2 * (self.width + self.height)

    rect = Rectangle(3, 4)
    assert rect.area() == 12
    assert rect.perimeter() == 14

    # Shapeは直接インスタンス化できない
    try:
        Shape()
    except TypeError:
        pass
    else:
        raise AssertionError("Should raise TypeError")


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
