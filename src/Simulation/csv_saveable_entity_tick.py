from Entity.entity_snapshot import EntitySnapshot
from Utils.vector2 import Vector2


class CSVSavableEntityTick:
    """The value portion of a CSV serializable Entity state row. This is separate from the Tick partition because the tick portion is the dictionary key."""
    _id: str
    _name: str
    _layerName: str
    _active: bool
    _alive: bool
    _environmentIntegers: dict[str, int]
    _environmentBools: dict[str, bool]
    _environmentStrings: dict[str, str]
    _environmentFloats: dict[str, float]
    _injectionVars: dict[str, object]
    _age: int
    _position: Vector2

    def __init__(self, entity: EntitySnapshot):
        self._id = entity.get_id()
        self._name = entity.get_name()
        self._layerName = entity.get_layer()
        self._active = entity.get_active()
        self._alive = entity.alive()
        self._environmentIntegers = entity.get_int_env_vars_raw()
        self._environmentBools = entity.get_bool_env_vars_raw()
        self._environmentStrings = entity.get_string_env_vars_raw()
        self._environmentFloats = entity.get_float_env_vars_raw()
        self._injectionVars = entity.get_injection_vars_raw()
        self._age = entity.get_age()
        self._position = entity.get_position()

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

    def get_name(self) -> str:
        return self._name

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

    def get_injection_vars(self) -> dict[str, object]:
        return self._injectionVars

    def get_position(self) -> Vector2:
        return self._position

    def get_age(self) -> int:
        return self._age

    def alive(self) -> bool:
        return self._alive
