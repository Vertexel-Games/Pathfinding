import random
from typing import Any

from Entity.entity import Entity


class DefaultEntity(Entity):

    def tick(self, world: list[Any]) -> None:
        super().tick(world)
        self._environment_variables_float["GPA"] = random.uniform(0.0, 4.0)
