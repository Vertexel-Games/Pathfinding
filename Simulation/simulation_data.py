from dataclasses import dataclass

from Entity.entity import Entity


@dataclass
class SimulationData():
    """Dataclass that describes data for a simulation."""

    actors: dict[str, Entity]
    tilemap: list[ObjectData]
    renderLayers: dict[int, str]
