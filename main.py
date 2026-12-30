# this file is really for testing because the project is built more as a package
import math
import random
import threading
import time

from Entity.default_entity import DefaultEntity
from Objects.object import Object
from Simulation.simulation import Simulation
from Simulation.simulation_data import SimulationData
from Simulation.simulation_output_formatter import SimulationOutputFormatter
from Simulation.simulation_output_mode import SimulationOutputMode
from Simulation.simulation_state import SimulationState
from Utils.vector2 import Vector2

sim_data = SimulationData(
    "Default Data",
    [
        DefaultEntity("default", True, True, Vector2(0, 0), dict(), {"hp": 67, "birthday_month": 11},
                      {"nickname": "Super Default Man", "favorite_food": "pizza"},
                      {"employed": True, "created_in_c++": False},
                      {"favorite_number": math.pi, "GPA": 3.97}, "Default", None)
    ], [Object("default_layer", True, dict(), dict(), dict(), dict(), 0, Vector2(6, 7), None, "default object")],
    240, {0: "default_layer"}
)


def print_state(state: SimulationState) -> None:
    print(state.get_tick())


r = random.uniform(0, 100000)
print(r)
s = Simulation(sim_data, True, SimulationOutputMode.DUMP, SimulationOutputFormatter.CSV, None,
               f"Simulation/Sim{r}", "data.json")

s.run()

t = threading.Thread(target=s.forever, daemon=True)
t.start()

time.sleep(2)

s.stop()
