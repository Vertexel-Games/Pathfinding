# this file is really for testing because the project is built more as a package
import random
import threading
import time

from Entity.default_entity import DefaultEntity
from Simulation.simulation import Simulation
from Simulation.simulation_data import SimulationData
from Simulation.simulation_output_formatter import SimulationOutputFormatter
from Simulation.simulation_output_mode import SimulationOutputMode
from Simulation.simulation_state import SimulationState
from Utils.vector2 import Vector2

sim_data = SimulationData(
    "Default Data",
    [
        DefaultEntity("default", True, True, Vector2(0, 0), dict(), dict(), dict(), dict(), dict(), "Default", None)
    ], [],
    240, {0: "default_layer"}
)


def print_state(state: SimulationState) -> None:
    print(state.get_tick())


s = Simulation(sim_data, True, SimulationOutputMode.DUMP, SimulationOutputFormatter.CSV, None,
               f"Simulation/Sim{random.randint(0, 10000)}", "data.json")

s.run()

t = threading.Thread(target=s.forever, daemon=True)
t.start()

time.sleep(2)

s.stop()
