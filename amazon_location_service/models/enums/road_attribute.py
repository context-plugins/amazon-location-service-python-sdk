from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RoadAttribute(str, Enum):
    BRIDGE = "Bridge"
    BUILT_UP_AREA = "BuiltUpArea"
    CONTROLLED_ACCESS_HIGHWAY = "ControlledAccessHighway"
    DIRT_ROAD = "DirtRoad"
    DIVIDED_ROAD = "DividedRoad"
    MOTORWAY = "Motorway"
    PRIVATE_ROAD = "PrivateRoad"
    RAMP = "Ramp"
    RIGHT_HAND_TRAFFIC = "RightHandTraffic"
    ROUNDABOUT = "Roundabout"
    TUNNEL = "Tunnel"
    UNDER_CONSTRUCTION = "UnderConstruction"

    __str__ = str.__str__


RoadAttributeOrStr: TypeAlias = Annotated[RoadAttribute | str, open_enum_validator(RoadAttribute)]
