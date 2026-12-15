from Graphics.animation import Animation


class SpriteSystem:
    """A reusable animation state system. Almost comparable to a Unity Animation Controller.

    Not yet implemented."""

    _name: str
    _animations: dict[str, Animation]
    _default_animation: str

    def __init__(self, name: str, animations: dict[str, Animation], default_animation: str) -> None:
        self._name = name
        self._animations = animations
        self._default_animation = default_animation
