# this file is really for testing because the project is built more as a package
import threading

from Entity.default_entity import DefaultEntity
from Simulation.simulation import Simulation
from Simulation.simulation_data import SimulationData
from Simulation.simulation_output_formatter import SimulationOutputFormatter
from Simulation.simulation_output_mode import SimulationOutputMode
from Simulation.simulation_state import SimulationState

sim_data = SimulationData(
    "Default Data", [DefaultEntity("default")], [], 240, {0: "default_layer"}
)


def print_state(state: SimulationState) -> None:
    print(state.get_tick())


s = Simulation(sim_data, True, SimulationOutputMode.DUMP, SimulationOutputFormatter.CSV, True, 10, None, None, None,
               "eadgsdg")

s.run()

t = threading.Thread(target=s.forever, daemon=True)
t.start()

i = 0
while i < 1000000:
    i += 1
