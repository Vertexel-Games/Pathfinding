from Entity.entity import Entity
from Entity.entity_snapshot import EntitySnapshot
from Objects.object import Object
from Objects.object_snapshot import ObjectSnapshot
from Simulation.simulation_data import SimulationData


class SimulationState:
    """A state of a simulation. Creating with data will result in the assumption of a non-active state, meaning this state
    will be created as if it is the first simulation state."""

    _tick: int

    # REALTIME - same objects, get repeatedly modified to the same memory address,
    # shared between multiple SimulationStates
    _actors: list[Entity]
    _objects: list[Object]

    # FROZEN - immutable snapshots, do not change, unique to this State
    _frozen_actors: list[EntitySnapshot]
    _frozen_objects: list[ObjectSnapshot]

    _data: SimulationData | None = None

    def __init__(self, tick: int, actors: list[Entity], objects: list[Object],
                 data: SimulationData | None = None):
        if data:
            # we're using first simulation mode, create everything from data automatically
            # basically zero-initialization
            self._tick = 0
            self._actors = data.actors
            self._objects = data.objects
            self._frozen_actors = SimulationState._freeze_actors(data.actors)
            self._frozen_objects = SimulationState._freeze_objects(data.objects)
            self._data = data

        else:
            # we'll build from previous state and keep data null
            self._tick = tick
            self._actors = actors
            self._objects = objects
            self._frozen_actors = SimulationState._freeze_actors(actors)
            self._frozen_objects = SimulationState._freeze_objects(objects)

    @staticmethod
    def _freeze_actors(actors: list[Entity]) -> list[EntitySnapshot]:
        ls: list[EntitySnapshot] = []
        for i in actors:
            ls.append(EntitySnapshot(i))
        return ls

    @staticmethod
    def _freeze_objects(objects: list[Object]) -> list[ObjectSnapshot]:
        ls: list[ObjectSnapshot] = []
        for i in objects:
            ls.append(ObjectSnapshot(i))
        return ls

    def get_tick(self) -> int:
        return self._tick

    def get_mutable_actors(self) -> list[Entity]:
        return self._actors

    def get_mutable_objects(self) -> list[Object]:
        return self._objects

    def get_frozen_actors(self) -> list[EntitySnapshot]:
        return self._frozen_actors

    def get_frozen_objects(self) -> list[ObjectSnapshot]:
        return self._frozen_objects
