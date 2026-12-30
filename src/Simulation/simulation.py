import json
import os
import time
from datetime import datetime
from pathlib import Path
from typing import Callable, Final

from Objects.object import Object
from Simulation.csv_saveable_entity_tick import CSVSavableEntityTick
from Simulation.csv_saveable_object_tick import CSVSavableObjectTick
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

    def _await_tick_time_ms(self) -> float:
        """Calculates the delay between ticks given the ticks per second."""

        # 240 TPS
        # 1000 ms in one second
        # 1000 / 240 = Tick Delay
        # time.sleep uses seconds
        # so Tick Delay / 1000
        # gives us tick delay in seconds
        s = (1000 / self._data.ticks_per_second) / 1000

        return s

    _object_csv_header_row: Final[list[str]] = ["ID", "Tick", "Layer", "Active",
                                                "Priority", "Position X", "Position Y"]

    _entity_csv_header_row: Final[list[str]] = ["ID", "Tick", "Layer", "Active", "Alive", "Age", "Position X",
                                                "Position Y"]

    # state, we'll save this in the simulation
    # the state DEFINES what the state of the simulation is
    _state: SimulationState

    _full_state: list[SimulationState]

    # data, keep it loaded. the data is just DECLARING the objects available
    # in the simulation
    _data: SimulationData

    _do_output_file: bool
    _file: str
    _filemode: SimulationOutputMode
    _file_output_format: SimulationOutputFormatter
    _stream_custom_func: Callable[[SimulationState], None] | None
    _dump_custom_func: Callable[[list[SimulationState]], None] | None
    _output_directory: str

    # actors in the world that are instantiated
    _actors: list[Entity]

    # world objects that are already instantiated
    _objects: list[Object]

    # track ticks
    # we set to -1 because we naturally want ticks to be 0-index based,
    # because it's the most programmatic first number, but remember that we increase the tick number BEFORE
    # we set the state
    _ticks: int = -1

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
            starting_state: SimulationState | None = None,
            output_directory: str = "",
            json_filename: str = "data.json"
    ) \
            -> None:

        """Simply creates the Simulation. Doesn't start it."""

        # set our data first
        self._data = sim_data

        # if we have no starting state, make a new simulation state from DATA.
        # otherwise, use the starting state
        self._full_state = []
        if starting_state is None:
            self._set_state(SimulationState(self._ticks, self._data.actors, self._data.objects, self._data))
        else:
            self._set_state(starting_state)

        self._do_output_file = should_output_file
        self._file_output_format = SimulationOutputFormatter(stream_format)
        self._filemode = SimulationOutputMode(output_mode)
        self._output_directory = output_directory
        self._file = json_filename

        # set our own personal copy of actors/objects to the MUTABLE ones
        self._actors = self._state.get_mutable_actors()
        self._objects = self._state.get_mutable_objects()

        if not self._data.is_valid(self._state):
            raise SyntaxError(
                f"Simulation Data: '{sim_data.name}' does not define certain layers, actors, or objects referenced in this Simulation State.")

        if self._do_output_file:
            if (self._output_directory is not None) or (self._output_directory != ""):
                directory = Path(self._output_directory)
                try:
                    directory.mkdir()
                    print("Directory created successfully.")

                except FileExistsError:
                    raise FileExistsError("The specified path already exists.")

                except FileNotFoundError:
                    raise FileNotFoundError("The parent directory does not exist.")

                except PermissionError:
                    raise PermissionError("Permission denied.")

                except OSError as error:
                    raise OSError("Directory creation failed:", error)

    def _write_all_json(self) -> None:
        """Writes ALL state to json."""

        with open(self._output_directory + "\\" + self._file, "a") as file:
            file.write(json.dumps(self._full_state))

    def _init_dump_csv_dirs(self) -> Path:
        directory = Path(
            f"{
            self._output_directory
            }\\{
            Simulation.str_simulation_root_folder_name_generator(
                datetime.now().day, datetime.now().month, datetime.now().year, datetime.now().hour, datetime.now().minute
            )
            }"
        )

        return directory

    def object_entity_assembly(self, entities: dict[str, dict[int, CSVSavableEntityTick]],
                               objects: dict[str, dict[int, CSVSavableObjectTick]]):
        # python lists are reference types,
        # in fact, everything in python is a reference type,
        # so these lists will get modified properly

        # object/entity assembly
        # for every state we have stored
        for state in self._full_state:

            # for every FROZEN object IN THAT STATE
            for obj in state.get_frozen_objects():
                # initialize a new dictionary at the id of that object
                # IF it's not already initialized, making a new dictionary here will
                # reset everything so be careful
                if obj.get_id() not in objects.keys():
                    objects[
                        obj.get_id()
                    ] = dict()

                # then, at the id of that object, at the state whose
                # tick is state.get_tick(), create a new savable
                # tick state from the object itself
                objects[
                    obj.get_id()
                ][
                    state.get_tick()
                ] = CSVSavableObjectTick(obj)

            # for every FROZEN entity IN THAT STATE
            for ent in state.get_frozen_actors():

                # initialize a new dictionary at the id of that entity
                # IF it's not already initialized, making a new dictionary here will
                # reset everything so be careful
                if ent.get_id() not in entities.keys():
                    entities[
                        ent.get_id()
                    ] = dict()

                # then, at the id of that entity, at the state whose
                # tick is state.get_tick(), create a new savable
                # tick state from the entity itself
                csv_savable = CSVSavableEntityTick(ent)
                entities[
                    ent.get_id()
                ][
                    state.get_tick()
                ] = csv_savable

    def _write_all_csv(self) -> None:
        """Writes ALL state to csv."""

        # init folder structure
        directory = self._init_dump_csv_dirs()
        object_directory: str = f"{str(directory)}\\Objects"
        entity_directory: str = f"{str(directory)}\\Entities"

        os.mkdir(directory)
        os.mkdir(object_directory)
        os.mkdir(entity_directory)

        # this inverts the structure properly from:

        # List
        #    State1
        #    	Tick:1
        #    	Objects:
        #    		 OBJ_A:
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

        objects: dict[str, dict[int, CSVSavableObjectTick]] = dict()
        entities: dict[str, dict[int, CSVSavableEntityTick]] = dict()

        self.object_entity_assembly(entities, objects)

        # saving all objects/ents
        # for each individual converted object
        for obj in objects:
            # initialize the directory and file for saving by ID
            p = f"{object_directory}\\object_{obj}"
            os.mkdir(p)

            fpath: str = f"{p}\\object_{obj}.csv"
            with open(fpath, "x") as _:
                pass

            # = this object's converted map of ticks and states
            objs = objects[obj]

            # write the header of CSV file
            CSVHelper.write_row(
                fpath,
                self._object_csv_header_row +
                [intColumnName for intColumnName in
                 objs[0].get_int_env_vars().keys()] +  # .keys() gives us the name of the variable in the dictionary
                [strColumnName for strColumnName in objs[0].get_string_env_vars().keys()] +
                [boolColumnName for boolColumnName in objs[0].get_bool_env_vars().keys()] +
                [floatColumnName for floatColumnName in objs[0].get_float_env_vars().keys()]
            )

            # write the actual ticks
            for tick in objs:
                o = objs[tick]
                CSVHelper.write_row(fpath, [o.get_id(), tick, o.get_layer(), o.get_active(),
                                            o.get_priority(), o.get_position().x,
                                            o.get_position().y] + o.int_vars_to_array_string() + o.str_vars_to_array_string() + o.bool_vars_to_array_string() + o.float_vars_to_array_string())

        for entity_id in entities:
            p = f"{entity_directory}\\entity_{entity_id}"
            os.mkdir(p)

            fpath: str = f"{p}\\entity_{entities[entity_id][0].get_name()}.csv"
            with open(fpath, "x") as _:
                pass

            entity_tick_row = entities[entity_id]

            # first row/header + vars
            CSVHelper.write_row(
                fpath,
                self._entity_csv_header_row +
                [intColumnName for intColumnName in
                 entity_tick_row[
                     0].get_int_env_vars().keys()] +  # .keys() gives us the name of the variable in the dictionary
                [strColumnName for strColumnName in entity_tick_row[0].get_string_env_vars().keys()] +
                [boolColumnName for boolColumnName in entity_tick_row[0].get_bool_env_vars().keys()] +
                [floatColumnName for floatColumnName in entity_tick_row[0].get_float_env_vars().keys()]
            )

            for tick in entity_tick_row:
                row = entity_tick_row[tick]
                CSVHelper.write_row(fpath,
                                    [row.get_id(), tick, row.get_layer(), row.get_active(), row.alive(), row.get_age(),
                                     row.get_position().x,
                                     row.get_position().y] + row.int_vars_to_array_string() + row.str_vars_to_array_string() + row.bool_vars_to_array_string() + row.float_vars_to_array_string())

    def _cstream(self) -> None:
        """Allows the user to decide how to handle the current state data."""

        if self._stream_custom_func is not None:
            self._stream_custom_func(self._state)

    def _custom_dump(self) -> None:
        """Gives the user the option of what to do at the end of the simulation during stop()."""

        if self._dump_custom_func is not None:
            self._dump_custom_func(self._full_state)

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
                self._full_state = []
                return
            else:
                # we're not using None, so append current state on every filemode
                # set_state already appends state

                if self._filemode == SimulationOutputMode.CUSTOM_STREAM:
                    self._cstream()

                # dump variants are handled automatically at stop().
        else:
            return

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
                # this will make SNAPSHOTS of entities/objects
                sim: SimulationState = SimulationState(self._ticks, self._actors, self._objects)

                self._set_state(sim)

                self._out()

    def stop(self) -> None:
        """Stops the simulation. If the output mode is set to a Dump variant, this will invoke the file writing."""
        self._running = False

        if self._filemode == SimulationOutputMode.DUMP:
            self._dump()
        elif self._filemode == SimulationOutputMode.CUSTOM_DUMP:
            self._custom_dump()

    def int_variables(self) -> dict[str, int]:
        return self._predefined_variables_int

    def str_variables(self) -> dict[str, str]:
        return self._predefined_variables_str

    def bool_variables(self) -> dict[str, bool]:
        return self._predefined_variables_bool

    def float_variables(self) -> dict[str, float]:
        return self._predefined_variables_float
