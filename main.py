# this file is really for testing because the project is built more as a package
from Simulation.simulation import Simulation
from Simulation.simulation_data import SimulationData

s = Simulation(SimulationData(dict(), [], 240, dict()))

s.forever()
