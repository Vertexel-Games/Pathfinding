from enum import unique, auto, StrEnum


@unique
class SimulationOutputMode(StrEnum):
    STREAM = auto()
    """stream the file contents over time, deleting the last n Simulation States. this saves memory but is volatile."""

    DUMP = auto()
    """Do not stream the file, save all Simulation States in local memory, and automatically dump them."""

    NONE = auto()
    """Does nothing with the contents, simply discards them."""

    CUSTOM_STREAM = auto()
    """The user may provide the function that does anything with the streamed states. Does not automatically write to file."""

    CUSTOM_DUMP = auto()
    """When execution is finished, dumps all SimulationStates on a custom user-provided function."""
