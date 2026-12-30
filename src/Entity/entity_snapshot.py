from Entity.entity import Entity
from Graphics.sprite import Sprite
from Utils.vector2 import Vector2


class EntitySnapshot:
    """A special "snapshot" view of an Entity. Necessary because we cannot create copies of Entity as it is an abstract class,
    but we need frozen states to be able to save to full state without having the same memory address getting remodified each time."""

    _id: str
    _name: str
    _active: bool
    _alive: bool
    _age: int

    _position: Vector2

    # injected dynamically, cannot be CSV saved, relative only to this entity
    _injection_variables: dict[str, object]

    # relative to this entity only, contains special environment variables the entity has decided it wants to save to csv.
    _environment_variables_int: dict[str, int]
    _environment_variables_str: dict[str, str]
    _environment_variables_bool: dict[str, bool]
    _environment_variables_float: dict[str, float]

    _layerName: str

    _sprite: Sprite | None = None

    def __init__(self, entity: Entity) -> None:
        # all entities are active by default
        self._name = entity.get_name()
        self._id = entity.get_id()
        self._active = entity.get_active()
        self._alive = entity.alive()
        self._age = entity.get_age()
        self._position = entity.get_position()
        self._injection_variables = entity.get_injection_vars_raw().copy()
        self._environment_variables_int = entity.get_int_env_vars_raw().copy()
        self._environment_variables_str = entity.get_string_env_vars_raw().copy()
        self._environment_variables_bool = entity.get_bool_env_vars_raw().copy()
        self._environment_variables_float = entity.get_float_env_vars_raw().copy()
        self._layerName = entity.get_layer()
        self._sprite = entity.get_sprite()

    def get_name(self) -> str:
        return self._name

    def get_id(self) -> str:
        return self._id

    def get_layer(self) -> str:
        return self._layerName

    def get_active(self) -> bool:
        return self._active

    def get_int_env_vars(self) -> list[int]:
        return [v for v in self._environment_variables_int.values()]

    def get_string_env_vars(self) -> list[str]:
        return [v for v in self._environment_variables_str.values()]

    def get_bool_env_vars(self) -> list[bool]:
        return [v for v in self._environment_variables_bool.values()]

    def get_float_env_vars(self) -> list[float]:
        return [v for v in self._environment_variables_float.values()]

    def get_injection_vars(self) -> list[object]:
        return [v for v in self._injection_variables.values()]

    def get_int_env_vars_raw(self) -> dict[str, int]:
        return self._environment_variables_int

    def get_string_env_vars_raw(self) -> dict[str, str]:
        return self._environment_variables_str

    def get_bool_env_vars_raw(self) -> dict[str, bool]:
        return self._environment_variables_bool

    def get_float_env_vars_raw(self) -> dict[str, float]:
        return self._environment_variables_float

    def get_injection_vars_raw(self) -> dict[str, object]:
        return self._injection_variables

    def get_position(self) -> Vector2:
        return self._position

    def get_age(self) -> int:
        return self._age

    def alive(self) -> bool:
        return self._alive

    def get_sprite(self) -> Sprite | None:
        return self._sprite
