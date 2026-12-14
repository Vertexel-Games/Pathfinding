from dataclasses import dataclass


@dataclass
class Vector2:
    x:float = 0
    y:float = 0

    def __add__(self, other) -> Vector2:
        return Vector2(self.x + other.x, self.y + other.y)

    def __sub__(self, other) -> Vector2:
        return Vector2(self.x - other.x, self.y - other.y)

    def __mul__(self, other) -> Vector2:
        return Vector2(self.x * other.x, self.y * other.y)

    def __truediv__(self, other) -> Vector2:
        return Vector2(self.x / other.x, self.y / other.y)

    def __pow__(self, power, modulo=None):
        return Vector2(self.x ** power.x, self.y ** power.y)

    def __lt__(self, other) -> bool:
        return self.x < other.x and self.y < other.y

    def __gt__(self, other) -> bool:
        return self.x > other.x and self.y > other.y

    def __eq__(self, value: object, /) -> bool:
        assert(isinstance(value,Vector2))

        if isinstance(value,Vector2):
            return self.x == value.x and self.y == value.y

        return False

    def __ne__(self, value: object, /) -> bool:
        return not (self == object)

    def __invert__(self):