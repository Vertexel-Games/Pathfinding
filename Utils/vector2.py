from dataclasses import dataclass


@dataclass
class Vector2:
    x: float = 0
    y: float = 0

    def __add__(self, other) -> Vector2:
        assert (isinstance(other, Vector2))

        if isinstance(other, Vector2):
            return Vector2(self.x + other.x, self.y + other.y)
        else:
            raise ValueError(f"Cannot perform operation: {type(self).__name__} + {type(other).__name__}")

    def __sub__(self, other) -> Vector2:
        assert (isinstance(other, Vector2))

        if isinstance(other, Vector2):
            return Vector2(self.x - other.x, self.y - other.y)
        else:
            raise ValueError(f"Cannot perform operation: {type(self).__name__} - {type(other).__name__}")

    def __mul__(self, other: Vector2) -> Vector2:
        assert (isinstance(other, Vector2))

        if isinstance(other, Vector2):
            return Vector2(self.x * other.x, self.y * other.y)
        else:
            raise ValueError(f"Cannot perform operation: {type(self).__name__} * {type(other).__name__}")

    def __truediv__(self, other) -> Vector2:
        assert (isinstance(other, Vector2))

        if isinstance(other, Vector2):
            return Vector2(self.x / other.x, self.y / other.y)
        else:
            raise ValueError(f"Cannot perform operation: {type(self).__name__} / {type(other).__name__}")

    def __pow__(self, power, modulo=None):
        assert (isinstance(power, Vector2))

        if isinstance(power, Vector2):
            return Vector2(self.x ** power.x, self.y ** power.y)
        else:
            raise ValueError(f"Cannot perform operation: {type(self).__name__} ** {type(power).__name__}")

    def __lt__(self, other) -> bool:
        assert (isinstance(other, Vector2))

        if isinstance(other, Vector2):
            return self.x < other.x and self.y < other.y
        else:
            raise ValueError(f"Cannot perform operation: {type(self).__name__} < {type(other).__name__}")

    def __gt__(self, other) -> bool:
        assert (isinstance(other, Vector2))

        if isinstance(other, Vector2):
            return self.x > other.x and self.y > other.y
        else:
            raise ValueError(f"Cannot perform operation: {type(self).__name__} > {type(other).__name__}")

    def __eq__(self, value: object, /) -> bool:
        assert (isinstance(value, Vector2))

        if isinstance(value, Vector2):
            return self.x == value.x and self.y == value.y
        else:
            raise ValueError(f"Cannot perform operation: {type(self).__name__} == {type(value).__name__}")

    def __ne__(self, value: object, /) -> bool:
        return not (self == object)

    def __invert__(self):
        return Vector2(self.x * -1, self.y * -1)
