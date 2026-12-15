import time
from collections.abc import Callable
from typing import Any

from Objects.object import Object
from Simulation.simulation_data import SimulationData
from Simulation.simulation_state import SimulationState
from src.Entity.entity import Entity


class Simulation:
    """
    A scene that contains objects, the world, and a reference to simulation data.

    API:

    __init__: Although this might be scary to re-call, calling this will just reset the full state of the simulation.
    note that you'll need to keep your own simulation data nearby. You only need to provide the optional starting state, simulation data,
    and an optional out stream(external setter function).
    """

    # state, we'll save this in the simulation
    # the state DEFINES what the state of the simulation is
    _state: SimulationState

    # data, keep it loaded. the data is just DECLARING the objects available
    # in the simulation
    _data: SimulationData

    # stream over time if the user desires
    _full_state: list[SimulationState]
    _stream: Callable[[SimulationState], Any] | None

    # actors in the world that are instantiated
    _actors: dict[str, Entity]

    # world objects that are already instantiated
    _objects: list[Object]

    # control execution
    _paused: bool = False

    # track ticks
    _ticks: int = 0

    # track whether we're actively running or not
    _running: bool = False

    def __init__(self, sim_data: SimulationData, starting_state: SimulationState | None = None,
                 out: Callable[[SimulationState], Any] | None = None) -> None:
        """Simply creates the Simulation. Doesn't start it."""

        if not sim_data.is_valid():
            raise SyntaxError(
                f"Simulation Data: \"{sim_data.name}\" does not define certain layers, actors, or objects referenced in this Simulation State.")

        # set our data
        self._data = sim_data

        # if we have no starting state, make a new simulation state from DATA.
        # otherwise, use the starting state
        if starting_state is None:
            self._state = SimulationState(self._ticks, self._data.actors, self._data.objects, self._data)
        else:
            self._state = starting_state

        # set our optional out stream
        self._stream = out

    def _await_tick_time_ms(self) -> int:
        return round(1000 / self._data.ticks_per_second)

    def _out_stream(self) -> None:
        if self._stream is not None:
            l: int = len(self._full_state)
            if l > 0:
                s: SimulationState = self._full_state[l - 1]
                self._stream(s)

    def _tick(self) -> None:
        """Ticks the simulation."""
        time.sleep(self._await_tick_time_ms())
        self._ticks += 1

    def _update_actors(self) -> None:
        """Updates all actors active."""
        for i in self._actors:
            self._actors[i].tick()

    def _update_world(self) -> None:
        """Updates all objects active."""
        for i in self._objects:
            i.tick()

    def _set_state(self, state: SimulationState) -> None:
        """Sets the current state to a new one."""

    def run(self) -> None:
        """Runs the simulation."""

        self._running = True

    def pause(self) -> None:
        """Pauses the simulation's updates. All update calls will be discarded."""
        self._paused = True

    def unpause(self) -> None:
        """Pauses the simulation's updates. All update calls will be discarded."""
        self._paused = False

    def forever(self) -> None:
        while self._running:
            if not self._paused:
                # tick the simulation
                self._tick()

                # upd all actors, THEN all global state
                self._update_actors()
                self._update_world()

                # update SimulationState after all updates
                sim: SimulationState = SimulationState(self._ticks, self._actors, self._objects)
                self._set_state(sim)

    def stop(self) -> None:
        """Stops the simulation. At this point, you should output your data."""
        self._running = False

    def data(self) -> list[SimulationState]:
        """Returns the full simulation data."""
        return self._full_state
