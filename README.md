# Pathfinding - Python Simulation Engine

--- 

## Overview

A pathfinding engine made in Python.
Uses `tkinter`, `pillow`, `numpy`, `pandas`, `ffmpeg`, and more.

Summary:

2D space represented in `Simulations`, `Simulations` have customizable
gravity and tilemaps.

`Entities` exist in scenes, and get customizable information about the world,
customizable gravity, names, sprite animations, etc.

`Simulations` get their data from `SimulationData` dataclasses

Do not plan to only have discrete integer based static `Simulations`, `Simulations` will have gravity and more
customization, allowing for actual physics

The main goal of the project is pathfinding, that includes static pathfinding and dynamic pathfinding. Dynamic
pathfinding however would require ML which I'm not too knowledgeable on right now so I'll implement later

No generative AI is being used to develop the project.

Plan to convert to pip package for modular use in other projects.

## Requirements

I want to make some bundled demo projects to prove the project works:

- `Conway's Game Of Life`: I want to implement Conway's Game Of Life in the project as a default Simulation. It should
  be very simple to implement given the nature of the scene.
- `Pixel Art`: I also want to showcase the ability to make pixel art animations using the simulation engine. It should
  be more than possible using tick speed manipulation and `ffmpeg`.
- `Maze`: The original idea of the project, one or more algorithms made to solve mazes as if they were actors in the
  world. This is the primary target use of the project anyway, algorithms and spatial simulations.

There are also some required features:

- `Embedded Simulations`: It would not be modular of me to manually make a new OS window for any `Simulation` that gets
  run. The user needs to be able to embed `Renders` of varying sizes. These `Renders` will provide a modular view of the
  `Simulation`, and must be natively included in the package as a tkinter component(Not necessarily a tkinter widget,
  but a reusable, detached, self-sufficient UI component class. This class will be injected into tk roots).
- `Async Simulations`: It would be undesirable if `Simulations` blocked the main thread. They have to be asynchronous.
- `IO-in, IO-out`: Must be file-friendly AND python-friendly. This means a `Simulation` must output results when
  finished, as either a file, a python object, or both. In addition, `Simulations`(data) must be out-of-the-box
  constructable from files.
    - Compatible in/out files must include `JSON` and `CSV`. `TOML`, `YAML`, and `CSV` are too complicated, offer
      little benefit in exchange for dev time, and would just be all around problematic to implement.
- `Video Export`: If the user enables rendering capabilities, they must also be able to allow `Pathfinding` to generate
  videos of the simulations, with user defined settings, if desired

## Plan

Three layers:

Simulation: ***ASYNCHRONOUS***, simply imported into the project, very little setup required. Will look similar to this:

```python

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

```

---

Render: ***Does NOT require Tkinter, requires Simulation. Synchronous.*** `Python Arcade` is not thread safe, `pygame`
is
not headless, and `tkinter` should not be in charge of rendering. Render provides images via pillow, with no other
responsibilities. With that said, `pycade` handles the
actual sprites, the `Simulation` layer handles the data, and `Render` produces images.
These images do nothing on their own, and in fact, Render needs to receive a request for the images in order to provide
them.

---

UI: ***Requires Simulation, Requires Render, Synchronous and main-thread dependent.*** `Tkinter` must be on the main
thread. It is a limitation of the framework. However, `Render` must also be on the main loop. This is also
non-negotiable,
pycade cannot access OpenGL on a background thread. It would also be improper to force the user to pass in a tk root
into a "`GraphicalPublicSpace`" manager, because it forces the UI to live in the project, which is counterintuitive and
violates the design philosophy of the package. The only other solution I have found is to bundle a UI component
compatible with
`tkinter` in the package, and make the user rely on

```python 
root.after(time_ms, func)
```

## Roadmap

- Parallelized Entities: A special `Entity Marker` that will flag an entity's behavior to be executed by the **GPU**,
  *if
  eligible for such a behavior*. This will enable astronomical amount of `Entities` simulating at once in some
  scenarios.


