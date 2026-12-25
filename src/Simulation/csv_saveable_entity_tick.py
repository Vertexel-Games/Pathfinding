from Entity.entity import Entity
from Utils.vector2 import Vector2


class CSVSaveableEntityTick:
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

    def __init__(self, entity: Entity):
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

    def get_injection_vars(self) -> list[object]:
        return [v for v in self._injectionVars.values()]

    def get_position(self) -> Vector2:
        return self._position

    def get_age(self) -> int:
        return self._age

    def alive(self) -> bool:
        return self._alive
