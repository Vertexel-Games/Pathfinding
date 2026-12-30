import uuid
from typing import Any

from Graphics.sprite import Sprite
from Utils.vector2 import Vector2


class Object:
    """An object in the world that gets Invoke()d when certain events happen. """

    _id: str
    _layer: str
    _sprite: Sprite | None
    _active: bool

    # objects also have env vars.
    # objects are different from entities because
    # they aren't meant to have advanced behaviors.
    # They also have access to advanced optimization markers.
    _environment_variables_int: dict[str, int]
    _environment_variables_str: dict[str, str]
    _environment_variables_bool: dict[str, bool]
    _environment_variables_float: dict[str, float]

    # objects can't have injection variables. this is more a design choice
    # because there's not REALLY anything that separates objects from entities besides serious optimization assumptions

    # they do however, have listeners and actions.
    # these need to be assembled at compile time(shouldn't change) except in python
    # we can't even enforce that sooo yeah. just a design choice

    # objects, in order to enforce this design philosophy of simplicity,
    # are not overridable. The user importing our package will
    # make STATIC Object()s, and make use of Listener Action pairs
    # that get checked each tick on every object. note that this requires a priority system

    _priority: int
    _position: Vector2

    _debug_name: str

    def __init__(self, layer: str, start_active: bool, env_vars_int: dict[str, int], env_vars_str: dict[str, str],
                 env_vars_bool: dict[str, bool],
                 env_vars_float: dict[str, float], priority: int, start_position: Vector2,
                 sprite: Sprite | None = None, debug_name: str = "") -> None:
        self._id = str(uuid.uuid4())  # random UUID (looks like 'f50ec0b7-f960-400d-91f0-c42a6d44e3d0')
        self._layer = layer
        self._sprite = sprite
        self._active = start_active

        self._environment_variables_int = env_vars_int.copy()
        self._environment_variables_str = env_vars_str.copy()
        self._environment_variables_bool = env_vars_bool.copy()
        self._environment_variables_float = env_vars_float.copy()

        self._priority = priority
        self._position = start_position

        self._debug_name = debug_name

    def tick(self, world: list[Any]) -> None:
        """Objects can tick, but because objects aren't override, this doesn't even actually really do anything besides a static update.
        Entities will perform meaningful behavior here, but Objects will still make use of listeners and actions."""
        if not self._active:
            return

    def get_id(self) -> str:
        return self._id

    def get_layer(self) -> str:
        return self._layer

    def get_active(self) -> bool:
        return self._active

    def get_int_env_vars(self) -> list[int]:
        return [v for v in self._environment_variables_int.values()]

    def get_str_env_vars(self) -> list[str]:
        return [v for v in self._environment_variables_str.values()]

    def get_bool_env_vars(self) -> list[bool]:
        return [v for v in self._environment_variables_bool.values()]

    def get_float_env_vars(self) -> list[float]:
        return [v for v in self._environment_variables_float.values()]

    def get_int_env_vars_raw(self) -> dict[str, int]:
        return self._environment_variables_int

    def get_str_env_vars_raw(self) -> dict[str, str]:
        return self._environment_variables_str

    def get_bool_env_vars_raw(self) -> dict[str, bool]:
        return self._environment_variables_bool

    def get_float_env_vars_raw(self) -> dict[str, float]:
        return self._environment_variables_float

    def get_priority(self) -> int:
        return self._priority

    def get_position(self) -> Vector2:
        return self._position

    def get_debug_name(self) -> str:
        return self._debug_name

    def get_sprite(self) -> Sprite | None:
        return self._sprite
