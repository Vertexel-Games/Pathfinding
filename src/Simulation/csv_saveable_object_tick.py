from Objects.object_snapshot import ObjectSnapshot
from Utils.vector2 import Vector2


class CSVSavableObjectTick:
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

    def __init__(self, obj: ObjectSnapshot):
        self._id = obj.get_id()
        self._layerName = obj.get_layer()
        self._active = obj.get_active()
        self._environmentIntegers = obj.get_int_env_vars_raw()
        self._environmentBools = obj.get_bool_env_vars_raw()
        self._environmentStrings = obj.get_str_env_vars_raw()
        self._environmentFloats = obj.get_float_env_vars_raw()
        self._priority = obj.get_priority()
        self._position = obj.get_position()

    def int_vars_to_array_string(self) -> list[str]:
        ls: list[str] = []

        for key in self._environmentIntegers:
            value = self._environmentIntegers[key]
            ls.append(str(value))

        return ls

    def bool_vars_to_array_string(self) -> list[str]:
        ls: list[str] = []

        for key in self._environmentBools:
            value = self._environmentBools[key]
            ls.append(str(value))

        return ls

    def str_vars_to_array_string(self) -> list[str]:
        ls: list[str] = []

        for key in self._environmentStrings:
            value = self._environmentStrings[key]
            ls.append(value)

        return ls

    def float_vars_to_array_string(self) -> list[str]:
        ls: list[str] = []

        for key in self._environmentFloats:
            value = self._environmentFloats[key]
            ls.append(str(value))

        return ls

    def get_id(self) -> str:
        return self._id

    def get_layer(self) -> str:
        return self._layerName

    def get_active(self) -> bool:
        return self._active

    def get_int_env_vars(self) -> dict[str, int]:
        return self._environmentIntegers

    def get_string_env_vars(self) -> dict[str, str]:
        return self._environmentStrings

    def get_bool_env_vars(self) -> dict[str, bool]:
        return self._environmentBools

    def get_float_env_vars(self) -> dict[str, float]:
        return self._environmentFloats

    def get_priority(self) -> int:
        return self._priority

    def get_position(self) -> Vector2:
        return self._position
