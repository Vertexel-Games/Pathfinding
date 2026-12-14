import moderngl

from Utils.vector2 import Vector2


class Sprite:
    """Sprites are very simple, they pretty much only need to store the image"""
    image: moderngl.Texture

    def __init__(self, image: moderngl.Texture) -> None:
        self.image = image

    def size(self) -> Vector2:
        return Vector2(self.image.size[0], self.image.size[1])

    def bytes(self) -> bytes:
        return self.image.read()
