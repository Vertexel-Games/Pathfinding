from dataclasses import dataclass

from Objects.object import Object
from src.Entity.entity import Entity


@dataclass
class SimulationData:
    """Dataclass that describes data for a simulation."""

    # debug
    name: str

    # functional portion
    actors: dict[str, Entity]
    objects: list[Object]
    ticks_per_second: int

    # in what order do sprites with this layer render in
    renderLayers: dict[int, str]

    def is_valid(self) -> bool:
        """Checks all layers, objects and actors referenced in a SimulationState. if the state references layers, actors or objects
        not defined in this data, an error is raised."""
