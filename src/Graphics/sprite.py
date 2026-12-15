import arcade

from src.Utils.vector2 import Vector2


class Sprite:
    """Sprites are very simple, they pretty much only need to store the image"""
    _texture: str
    _sprite: arcade.Sprite

    def __init__(self, _texture: str, _sprite: arcade.Sprite | None = None) -> None:
        self._texture = _texture
        if _sprite is not None:
            self._sprite = _sprite

    def size(self) -> Vector2:
        return Vector2(self._sprite.size[0], self._sprite.size[1])

    def bytes(self) -> bytes:
        return self._sprite.texture.image.tobytes()

    def flip(self) -> None:
        arcade.Sprite(self._texture, flipped_vertically=True)
