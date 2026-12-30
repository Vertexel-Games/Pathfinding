import uuid
from abc import ABC
from typing import Any

from Graphics.sprite import Sprite
from Utils.vector2 import Vector2


class Entity(ABC):
    """Actor in the Scene."""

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

    def __init__(self, name: str, startActive: bool, startAlive: bool, startPosition: Vector2,
                 inj_vars: dict[str, object],
                 env_vars_int: dict[str, int], env_vars_str: dict[str, str], env_vars_bool: dict[str, bool],
                 env_vars_float: dict[str, float], layer: str, sprite: Sprite | None = None) -> None:
        # all entities are active by default
        self._name = name
        self._id = str(uuid.uuid4())  # random UUID (looks like 'f50ec0b7-f960-400d-91f0-c42a6d44e3d0')
        self._active = startActive
        self._alive = startAlive
        self._age = 0
        self._position = startPosition
        self._injection_variables = inj_vars.copy()
        self._environment_variables_int = env_vars_int.copy()
        self._environment_variables_str = env_vars_str.copy()
        self._environment_variables_bool = env_vars_bool.copy()
        self._environment_variables_float = env_vars_float.copy()
        self._layerName = layer
        self._sprite = sprite

    # i dont' want to use Any if i don't have to, but child Entities should be able to import
    # SimulationState
    def tick(self, world: list[Any]) -> None:
        """Causes this Entity to tick. Child entities should update here. Only Entities that are Active can tick(), make sure to use super()"""
        if not self._active:
            return

        self._age += 1

    def render(self) -> None:
        """Child Entities should render here. Make sure to use super()"""

        if self._alive:
            return

    def kill(self) -> None:
        self._alive = True

    def set_active(self, active: bool) -> None:
        """Sets this entity active or inactive."""
        self._active = active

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
        ls: list[float] = []
        for i in self._environment_variables_float:
            ls.append(self._environment_variables_float[i])
        return ls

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
