import json
import os
import time
from datetime import datetime
from pathlib import Path
from typing import Callable, Final

from Objects.object import Object
from Simulation.csv_saveable_entity_tick import CSVSaveableEntityTick
from Simulation.csv_saveable_object_tick import CSVSaveableObjectTick
from Simulation.simulation_data import SimulationData
from Simulation.simulation_output_formatter import SimulationOutputFormatter
from Simulation.simulation_output_mode import SimulationOutputMode
from Simulation.simulation_state import SimulationState
from Utils.csv_helper import CSVHelper
from src.Entity.entity import Entity


class Simulation:
    """

    A scene that contains objects, the world, and a reference to simulation data.

    API:

    """

    @staticmethod
    def str_simulation_root_folder_name_generator(day: int, month: int, year: int, hour: int, minute: int) -> str:
        return f"Simulation_{day}_{month}_{year}_{hour}_{minute}"

    _object_csv_header_row: Final[list[str]] = ["ID", "Tick", "Layer", "Active",
                                                "Integer Environment Variables", "Boolean Environment Variables",
                                                "String Environment Variables", "Float Environment Variables",
                                                "Priority", "Position X", "Position Y"]

    _entity_csv_header_row: Final[list[str]] = ["ID", "Tick", "Layer", "Active", "Alive",
                                                "Integer Environment Variables", "Boolean Environment Variables",
                                                "String Environment Variables", "Float Environment Variables",
                                                "Injection Variables", "Age", "Position X", "Position Y"]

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
    _output_directory: str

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
            stream_function_setter: Callable[[SimulationState], None] | None = None,
            output_directory: str = "",
            json_filename: str = "data.json"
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
        self._output_directory = output_directory
        self._file = json_filename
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

        if (self._output_directory is not None) or (self._output_directory != ""):
            directory = Path(self._output_directory)
            try:
                directory.mkdir()
                print("Directory created successfully.")

            except FileExistsError:
                print("The specified path already exists.")

            except FileNotFoundError:
                print("The parent directory does not exist.")

            except PermissionError:
                print("Permission denied.")

            except OSError as error:
                print("Directory creation failed:", error)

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

        sdir = Path(
            f"{
            self._output_directory
            }\\{
            Simulation.str_simulation_root_folder_name_generator(
                datetime.now().day, datetime.now().month, datetime.now().year, datetime.now().hour, datetime.now().minute
            )
            }"
        )

        sobjs: str = f"{str(sdir)}\\Objects"
        sents: str = f"{str(sdir)}\\Entities"
        os.mkdir(sobjs)
        os.mkdir(sents)

        # this inverts the structure properly from:

        # List
        #    State1
        #    	Tick:1
        #    	Objects:
        #    		 Obj_fivsdjhfjhsd:
        #    			 stuff
        #    	Entities:
        #    		"MyEntity":
        #    			stuff
        #    ...
        #    StateN

        # to

        # {
        # 	tick:N
        # 	Value:
        # 	{
        # 		stuff
        # 	}
        # }

        # the only issue is that this is EXTREMELY inefficient and i don't feel like
        # actually learning normal DSA so umm yeah it's just going to take 10 hours to finish 👍
        objects: dict[str, dict[int, CSVSaveableObjectTick]] = dict()
        entities: dict[str, dict[int, CSVSaveableEntityTick]] = dict()
        for state in self._full_state:
            for obj in state.get_objects():
                objects[obj.get_id()][state.get_tick()] = CSVSaveableObjectTick(obj)
            for ent in state.get_actors():
                entities[ent.get_id()][state.get_tick()] = CSVSaveableEntityTick(ent)

        # now we have our objects
        # we can go through each of them and save

        for obj in objects:
            p = f"{sobjs}\\object_{obj}"
            os.mkdir(p)
            fpath: str = f"{p}\\object_{obj}.csv"
            with open(fpath, "x") as _:
                pass

            objs = objects[obj]
            CSVHelper.write_row(fpath, self._object_csv_header_row + [intColumnName for intColumnName in
                                                                      objs[0].get_int_env_vars()] + [strColumnName for
                                                                                                     strColumnName in
                                                                                                     objs[
                                                                                                         0].get_string_env_vars()] + [
                                    boolColumnName for boolColumnName in objs[0].get_bool_env_vars()] + [floatColumnName
                                                                                                         for
                                                                                                         floatColumnName
                                                                                                         in objs[
                                                                                                             0].get_float_env_vars()])

            for tick in objs:
                o = objs[tick]
                CSVHelper.write_row(fpath, [o.get_id(), tick, o.get_layer(), o.get_active(),
                                            o.get_int_env_vars(), o.get_bool_env_vars(), o.get_string_env_vars(),
                                            o.get_float_env_vars(), o.get_priority(), o.get_position().x,
                                            o.get_position().y])

        for ent in entities:
            p = f"{sents}\\object_{ent}"
            os.mkdir(p)
            fpath: str = f"{p}\\object_{ent}.csv"
            with open(fpath, "x") as _:
                pass

            ents = entities[ent]
            CSVHelper.write_row(fpath, self._entity_csv_header_row + [intColumnName for intColumnName in
                                                                      ents[0].get_int_env_vars()] + [strColumnName for
                                                                                                     strColumnName in
                                                                                                     ents[
                                                                                                         0].get_string_env_vars()] + [
                                    boolColumnName for boolColumnName in ents[0].get_bool_env_vars()] + [floatColumnName
                                                                                                         for
                                                                                                         floatColumnName
                                                                                                         in ents[
                                                                                                             0].get_float_env_vars()] + [
                                    injectionVar
                                    for
                                    injectionVar
                                    in ents[
                    0].get_injection_vars()])

            for tick in ents:
                e = ents[tick]
                CSVHelper.write_row(fpath, [e.get_id(), tick, e.get_layer(), e.get_active(), e.get_age(),
                                            e.get_position().x, e.get_position().y])

    def _write_partial_json(self) -> None:
        """Appends the current state to json."""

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
        else:
            print("Streaming is only supported by JSON formatting at the moment.")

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

                if self._filemode == SimulationOutputMode.STREAM and self._filemode != SimulationOutputFormatter.CSV:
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
            i.tick(self._full_state.copy())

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
