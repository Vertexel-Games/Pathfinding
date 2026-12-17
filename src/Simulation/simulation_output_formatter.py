from enum import auto, unique, StrEnum


@unique  # make sure we have unique members because why not
class SimulationOutputFormatter(StrEnum):
    JSON = auto()
    CSV = auto()
