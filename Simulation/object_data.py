from dataclasses import dataclass
from Objects.object import Object
from Utils.vector2 import Vector2

@dataclass
class ObjectData:
    object:Object
    position:Vector2
    render_layer:str
    sprite:SpriteSystem
