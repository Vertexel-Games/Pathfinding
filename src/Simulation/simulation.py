import json
import time
from typing import Callable

from Objects.object import Object
from Simulation.simulation_data import SimulationData
from Simulation.simulation_output_formatter import SimulationOutputFormatter
from Simulation.simulation_output_mode import SimulationOutputMode
from Simulation.simulation_state import SimulationState
from src.Entity.entity import Entity


class Simulation:
    """
    A scene that contains objects, the world, and a reference to simulation data.

    API:


    """

    # state, we'll save this in the simulation
    # the state DEFINES what the state of the simulation is
    _state: SimulationState
    # data, keep it loaded. the data is just DECLARING the objects available
    # in the simulation
    _data: SimulationData

    # stream over time if the user desires
    _do_output_file: bool
    _file: str
    _filemode: SimulationOutputMode
    _file_output_format: SimulationOutputFormatter
    _full_state: list[SimulationState] = []
    _delete_old_state: bool
    _max_old_states: int
    _stream_custom_func: Callable[[SimulationState], None] | None
    _dump_custom_func: Callable[[list[SimulationState]], None] | None

    # actors in the world that are instantiated
    _actors: list[Entity]
    # world objects that are already instantiated
    _objects: list[Object]
    # track ticks
    _ticks: int = 0

    # control execution
    _paused: bool = False
    # track whether we're actively running or not
    _running: bool = False

    # predefined, guaranteed to be completely flat, can be saved at runtime, but shared across all entities(not attached to any one particular entity, that is)
    # if you MUST have class-based variables here, your safest bet is to either use a string, and find a way to parse it back,
    # or use an int defined as binary but i really don't recommend that way
    _predefined_variables_int: dict[str, int]
    _predefined_variables_str: dict[str, str]
    _predefined_variables_bool: dict[str, bool]
    _predefined_variables_float: dict[str, float]

    def __init__(
            self,
            sim_data: SimulationData,
            should_output_file: bool,
            output_mode: SimulationOutputMode | str,
            stream_format: SimulationOutputFormatter | str = SimulationOutputFormatter.CSV,
            delete_old_states_when_streaming: bool = True,
            max_old_states: int = 10,
            starting_state: SimulationState | None = None,
            dump_function_setter: Callable[[list[SimulationState]], None] | None = None,
            stream_function_setter: Callable[[SimulationState], None] | None = None
    ) \
            -> None:

        """Simply creates the Simulation. Doesn't start it."""

        # set our data
        self._data = sim_data

        # if we have no starting state, make a new simulation state from DATA.
        # otherwise, use the starting state
        if starting_state is None:
            self._set_state(SimulationState(self._ticks, self._data.actors, self._data.objects, self._data))
        else:
            self._set_state(starting_state)

        self._do_output_file = should_output_file
        self._file_output_format = SimulationOutputFormatter(stream_format)
        self._filemode = SimulationOutputMode(output_mode)
        self._delete_old_state = delete_old_states_when_streaming
        self._max_old_states = max_old_states
        self._stream_custom_func = stream_function_setter
        self._dump_custom_func = dump_function_setter

        self._actors = self._state.get_actors()
        self._objects = self._state.get_objects()

        # if we are outputting, open the file once if it doesn't exist, THEN output it later
        if self._do_output_file:
            with open(self._file, "x") as _:
                pass

        if not self._data.is_valid(self._state):
            raise SyntaxError(
                f"Simulation Data: '{sim_data.name}' does not define certain layers, actors, or objects referenced in this Simulation State.")

        if self._max_old_states <= 0:
            raise ValueError(f"Simulation Data: '{sim_data.name}': max_old_states must be greater than 0")

    def _begin_write_any(self) -> None:
        """Begins any partial file writing by adding necessary filler."""

        if self._file_output_format == SimulationOutputFormatter.JSON:
            with open(self._file, "a") as file:
                file.write("{\n\"data\":[")

    def _finish_write_any(self) -> None:
        """Finishes any partial file writing by adding finishing touches if the file format requires it for validity."""

        if self._file_output_format == SimulationOutputFormatter.JSON:
            with open(self._file, "a") as file:
                file.write("]}")

    def _write_all_json(self) -> None:
        """Writes ALL state to json."""

        with open(self._file, "a") as file:
            file.write(json.dumps(self._full_state))

    def _write_all_csv(self) -> None:
        """Writes ALL state to csv."""

        # this is where things get ultra-sketchy
        # we now need to hand-pick what data can go in

        # because CSV files are flat KeyValuePairs basically, NO nesting allowed
        # but they're great for data science and stuff
        # CSV won't allow us to save injection variables because they're dynamic and everything will break catastrohpically
        # we can, however, use our Static Variables and Predefined Variables provided they are flat

    def _write_partial_json(self) -> None:
        """Appends the current state to json."""

    def _write_partial_csv(self) -> None:
        """Appends the current state to csv."""

    def _invoke_custom_dump_function(self) -> None:
        if self._dump_custom_func is not None:
            self._dump_custom_func(self._full_state)

    def _invoke_custom_stream_function(self) -> None:
        if self._stream_custom_func is not None:
            self._stream_custom_func(self._state)

    def _cstream(self) -> None:
        """Allows the user to decide how to handle the current state data."""

        self._invoke_custom_stream_function()

    def _cdump(self) -> None:
        """Gives the user the option of what to do at the end of the simulation during stop()."""

        self._invoke_custom_dump_function()

    def _stream(self) -> None:
        """Streams a small chunk of data to file, then deletes the old data."""

        if self._file_output_format == SimulationOutputFormatter.JSON:
            self._write_partial_json()
        elif self._file_output_format == SimulationOutputFormatter.CSV:
            self._write_partial_csv()

    def _dump(self) -> None:
        """Dumps all data at once to the file."""

        if self._file_output_format == SimulationOutputFormatter.JSON:
            self._write_all_json()
        elif self._file_output_format == SimulationOutputFormatter.CSV:
            self._write_all_csv()

    def _out(self) -> None:
        if self._do_output_file:
            if self._filemode == SimulationOutputMode.NONE:
                # none, so don't even save simulations to memory. Note that actors will be affected by this mode.
                return
            else:
                # we're not using None, so append current state on every filemode
                self._full_state.append(self._state)

                if self._filemode == SimulationOutputMode.STREAM:
                    self._stream()
                elif self._filemode == SimulationOutputMode.CUSTOM_STREAM:
                    self._cstream()

                # dump variants are handled automatically at stop().
        else:
            return

    def _await_tick_time_ms(self) -> int:
        """Calculates the delay between ticks given the ticks per second."""

        # 240 TPS
        # 1000 ms in one second
        # 1000 / 240 = Tick Delay
        # time.sleep uses seconds
        # so Tick Delay / 1000
        # gives us tick delay in seconds
        return round((1000 / self._data.ticks_per_second) / 1000)

    def _tick(self) -> None:
        """Ticks the simulation."""
        time.sleep(self._await_tick_time_ms())
        self._ticks += 1

    def _update_actors(self) -> None:
        """Updates all actors active."""
        for i in self._actors:
            i.tick(self._full_state.copy())

    def _update_world(self) -> None:
        """Updates all objects active."""
        for i in self._objects:
            pass
            i.tick()

    def _set_state(self, state: SimulationState) -> None:
        """Sets the current state to a new one."""
        self._state = state
        self._full_state.append(self._state)

    def run(self) -> None:
        """Runs the simulation."""

        self._running = True
        self._begin_write_any()

    def pause(self) -> None:
        """Pauses the simulation's updates. All update calls will be discarded."""
        self._paused = True

    def unpause(self) -> None:
        """Unpauses the simulation."""
        self._paused = False

    def forever(self) -> None:
        """Starts running the simulation forever."""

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

                self._out()

    def stop(self) -> None:
        """Stops the simulation. If the output mode is set to a Dump variant, this will invoke the file writing."""
        self._running = False

        if self._filemode == SimulationOutputMode.DUMP:
            self._dump()
        elif self._filemode == SimulationOutputMode.CUSTOM_DUMP:
            self._cdump()

        self._finish_write_any()

    def int_variables(self) -> dict[str, int]:
        return self._predefined_variables_int

    def str_variables(self) -> dict[str, str]:
        return self._predefined_variables_str

    def bool_variables(self) -> dict[str, bool]:
        return self._predefined_variables_bool

    def float_variables(self) -> dict[str, float]:
        return self._predefined_variables_float
