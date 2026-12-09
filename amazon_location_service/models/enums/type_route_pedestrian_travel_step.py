from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRoutePedestrianTravelStep(str, Enum):
    """Type of the step."""

    ARRIVE = "Arrive"
    CONTINUE = "Continue"
    DEPART = "Depart"
    KEEP = "Keep"
    ROUNDABOUT_ENTER = "RoundaboutEnter"
    ROUNDABOUT_EXIT = "RoundaboutExit"
    ROUNDABOUT_PASS = "RoundaboutPass"
    TURN = "Turn"

    __str__ = str.__str__


TypeRoutePedestrianTravelStepOrStr: TypeAlias = Annotated[
    TypeRoutePedestrianTravelStep | str, open_enum_validator(TypeRoutePedestrianTravelStep)
]
