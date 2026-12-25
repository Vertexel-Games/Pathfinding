from Objects.object import Object
from Utils.vector2 import Vector2


class CSVSaveableObjectTick:
    """The value portion of a CSV serializable Object state row. This is separate from the Tick partition because the tick portion is the dictionary key."""
    _id: str
    _layerName: str
    _active: bool
    _environmentIntegers: dict[str, int]
    _environmentBools: dict[str, bool]
    _environmentStrings: dict[str, str]
    _environmentFloats: dict[str, float]
    _priority: int
    _position: Vector2

    def __init__(self, obj: Object):
        self._id = obj.get_id()
        self._layerName = obj.get_layer()
        self._active = obj.get_active()
        self._environmentIntegers = obj.get_int_env_vars_raw()
        self._environmentBools = obj.get_bool_env_vars_raw()
        self._environmentStrings = obj.get_str_env_vars_raw()
        self._environmentFloats = obj.get_float_env_vars_raw()
        self._priority = obj.get_priority()
        self._position = obj.get_position()

    def get_id(self) -> str:
        return self._id

    def get_layer(self) -> str:
        return self._layerName

    def get_active(self) -> bool:
        return self._active

    def get_int_env_vars(self) -> list[int]:
        return [v for v in self._environmentIntegers.values()]

    def get_string_env_vars(self) -> list[str]:
        return [v for v in self._environmentStrings.values()]

    def get_bool_env_vars(self) -> list[bool]:
        return [v for v in self._environmentBools.values()]

    def get_float_env_vars(self) -> list[float]:
        return [v for v in self._environmentFloats.values()]

    def get_priority(self) -> int:
        return self._priority

    def get_position(self) -> Vector2:
        return self._position
