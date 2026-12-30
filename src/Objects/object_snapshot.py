from Graphics.sprite import Sprite
from Objects.object import Object
from Utils.vector2 import Vector2


class ObjectSnapshot:
    """A special "snapshot" view of an Object. Necessary because we cannot create copies of Object as it is an abstract class,
    but we need frozen states to be able to save to full state without having the same memory address getting remodified each time."""

    _id: str
    _layer: str
    _sprite: Sprite | None
    _active: bool

    _environment_variables_int: dict[str, int]
    _environment_variables_str: dict[str, str]
    _environment_variables_bool: dict[str, bool]
    _environment_variables_float: dict[str, float]

    _priority: int
    _position: Vector2

    _debug_name: str

    def __init__(self, obj: Object) -> None:
        # all entities are active by default
        self._id = obj.get_id()  # random UUID (looks like 'f50ec0b7-f960-400d-91f0-c42a6d44e3d0')
        self._layer = obj.get_layer()
        self._sprite = obj.get_sprite()
        self._active = obj.get_active()

        self._environment_variables_int = obj.get_int_env_vars_raw().copy()
        self._environment_variables_str = obj.get_str_env_vars_raw().copy()
        self._environment_variables_bool = obj.get_bool_env_vars_raw().copy()
        self._environment_variables_float = obj.get_float_env_vars_raw().copy()

        self._priority = obj.get_priority()
        self._position = obj.get_position()

        self._debug_name = obj.get_debug_name()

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
