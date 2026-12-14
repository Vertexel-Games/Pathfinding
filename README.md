# Pathfinding - Python Simulations

--- 

### Overview

A pathfinding experiment in python I'm working on.
Wanted to experiment with `tkinter`, `pymunk` maybe, a little `manim`, `sympy`,
`pillow`, `numpy`, `pandas`, and ofc `ffmpeg`.

Basic idea:

2D space represented in `Scenes`, `Scenes` have customizable
gravity and tilemaps.

`Actors` exist in scenes, and get customizable information about the world,
customizable gravity, names, sprite animations, etc.

`Scenes` can have success conditions, fail conditions, or go on infinitely

`Scenes` get their data from `Simulation` dataclasses

Also I don't plan to just have integer based static `Scenes`, `Scenes` will have gravity and more customization, allowing for actual physics

The main goal of the project is pathfinding, that includes static pathfinding and dynamic pathfinding. Dynamic pathfinding however would require ML which I'm not too knowledgeable on right now so I'll implement later

Also, **no AI is being used at all. It's just pretty lazy, and kinda lame. I genuinely like python and ML/math stuff so I want to do it myself**

In addition, I want to keep the project modular so I can eventually convert to a pip package, this would be cool for usage in other projects.

### Requirements

I want to make some test projects to prove the project works:
- `Conway's Game Of Life`: I want to implement Conway's Game Of Life in the project as a default Simulation. It should be very simple to implement given the nature of the scene.
- `Pixel Art`: I also want to showcase the ability to make pixel art animations using the simulation engine. It should be more than possible using tick speed manipulation and `ffmpeg`.
- `Maze`: The original idea of the project, one or more algorithms made to solve mazes as if they were actors in the world. This is the primary target use of the project anyway, algorithms and spatial simulations.

There are also some required features:
- `Embedded Simulations`: It would be unmodular of me to manually make a new OS window for any `Simulation` that gets run. The user needs to be able to embed `Renders` of varying sizes. These `Renders` will provide a modular view of the `Simulation`, and must be natively included in the package as a tkinter component(Not necessarily a tkinter widget, but a reusable, detatched, self-sufficient UI component class. This class will be injected into tk roots).
- `Async Scenes`: It would be terrible if `Scenes` blocked the main thread. They have to be asynchronous.
- `IO-in, IO-out`: Must be file-friendly AND python-friendly. This means a `Scene` must output results either over time or when finished, as either a file, a python object, or BOTH. In addition, `Simulations`(data) must be out-of-the-box constructable from files.
    - Compatible in/out files must include `JSON`, `XML`, `YAML`, `TOML`, and `CSV`

### Additional Notes

###### *note to self: python -O script.py will run python without assert statements*

This is my first public GitHub repository. Feedback is appreciated. I probably won't allow outside contribution, but that may change depending on how much visibility this gets.

Also, do not expect me to use industry standard python, or production worthy code. It WILL contain code smells and a lack of following python conventions.
