from abc import ABC
from typing import Any


class Entity(ABC):
    """Actor in the Scene."""

    _name: str
    _active: bool = True
    _dead: bool = False

    # injected dynamically, cannot be CSV saved, relative only to this entity
    _injection_variables: dict[str, object]

    # relative to this entity only, contains special environment variables the entity has decided it wants to save to csv.
    _environment_variables_int: dict[str, int]
    _environment_variables_str: dict[str, str]
    _environment_variables_bool: dict[str, bool]
    _environment_variables_float: dict[str, float]

    def __init__(self, name: str):
        # all entities are active by default
        self._active = True
        self._name = name

    # i dont' want to use Any if i don't have to, but child Entities should be able to import
    # SimulationState
    def tick(self, world: list[Any]) -> None:
        """Causes this Entity to tick. Child entities should update here. Only Entities that are Active can tick(), make sure to use super()"""
        if not self._active:
            return

    def render(self) -> None:
        """Child Entities should render here. Make sure to use super()"""

        if self._dead:
            return

    def kill(self) -> None:
        self._dead = True

    def set_active(self, active: bool) -> None:
        """Sets this entity active or inactive."""
        self._active = active

    def get_name(self) -> str:
        return self._name


class DefaultEntity(Entity):
    pass
