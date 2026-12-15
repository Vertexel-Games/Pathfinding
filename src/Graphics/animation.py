from dataclasses import dataclass

from Graphics.sprite import Sprite
from Utils.math import wrap_int


@dataclass
class Animation:
    _frames: list[Sprite]
    _frames_per_second: int
    _current_frame: int = 0

    def update(self) -> None:
        if len(self._frames) <= 0:
            return

        i: int = wrap_int(self._current_frame + 1, -1, len(self._frames), 2)
        self._current_frame = i

    def frame(self) -> Sprite:
        if len(self._frames) <= 0:
            raise ValueError("Cannot fetch current frame of this animation class when there are no frames loaded.")

        return self._frames[self._current_frame]
