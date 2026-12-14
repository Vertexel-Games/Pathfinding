from Entity.entity import Entity


class Simulation:
    """A scene that contains objects, the world, and a reference to simulation data."""
    actors: dict[str, Entity]
