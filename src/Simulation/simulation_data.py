from Objects.object import Object
from src.Entity.entity import Entity


class SimulationData:
    """Dataclass that describes data for a simulation."""

    # debug
    name: str

    # functional portion
    actors: list[Entity]
    objects: list[Object]
    ticks_per_second: int

    # in what order do sprites with this layer render in
    renderLayers: dict[int, str]

    def __init__(self, name: str, actors: list[Entity], objects: list[Object], ticks_per_second: int,
                 renderLayers: dict[int, str]):
        self.name = name
        self.actors = actors
        self.objects = objects
        self.ticks_per_second = ticks_per_second
        self.renderLayers = renderLayers

    def is_valid(self, state) -> bool:
        """Checks all layers, objects and actors referenced in a SimulationState. if the state references layers, actors or objects
        not defined in this data, an error is raised."""
        from Simulation.simulation_state import SimulationState

        if isinstance(state, SimulationState):

            acts = state.get_mutable_actors()

            for actor in acts:

                for i in self.actors:
                    if actor.get_name() != i.get_name():
                        return False

                    break

            return True

        else:
            raise ValueError(f"is_valid check for SimulationData: "
                             f"{self.name}: expected object of type "
                             f"{SimulationState.__name__}, got "
                             f"{type(state).__name__} instead")
