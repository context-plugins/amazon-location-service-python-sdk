from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeRoutePedestrianNotice(str, Enum):
    """Code corresponding to the issue."""

    ACCURATE_POLYLINE_UNAVAILABLE = "AccuratePolylineUnavailable"
    OTHER = "Other"
    VIOLATED_AVOID_DIRT_ROAD = "ViolatedAvoidDirtRoad"
    VIOLATED_AVOID_TUNNEL = "ViolatedAvoidTunnel"
    VIOLATED_PEDESTRIAN_OPTION = "ViolatedPedestrianOption"
    VIOLATED_AVOID_AREAS = "ViolatedAvoidAreas"

    __str__ = str.__str__


CodeRoutePedestrianNoticeOrStr: TypeAlias = Annotated[
    CodeRoutePedestrianNotice | str, open_enum_validator(CodeRoutePedestrianNotice)
]
