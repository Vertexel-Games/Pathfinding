from Entity.entity import Entity
from Objects.object import Object
from Simulation.simulation_data import SimulationData


class SimulationState:
    """A state of a simulation. Creating with data will result in the assumption of a non-active state, meaning this state
    will be created as if it is the first simulation state."""

    _tick: int
    _actors: dict[str, Entity]
    _objects: list[Object]
    _data: SimulationData | None = None

    def __init__(self, tick: int, actors: dict[str, Entity], objects: list[Object],
                 data: SimulationData | None = None):
        if data:
            # we're using first simulation mode, create everything from data automatically
            # basically zero-initialization
            self._tick = 0
            self._actors = data.actors
            self._objects = data.objects
            self._data = data

        else:
            # we'll build from previous state and keep data null
            self._tick = tick
            self._actors = actors
            self._objects = objects
