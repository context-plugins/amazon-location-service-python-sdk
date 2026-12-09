from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRouteVehicleTravelStep(str, Enum):
    """Type of the step."""

    ARRIVE = "Arrive"
    CONTINUE = "Continue"
    CONTINUE_HIGHWAY = "ContinueHighway"
    DEPART = "Depart"
    ENTER_HIGHWAY = "EnterHighway"
    EXIT = "Exit"
    KEEP = "Keep"
    RAMP = "Ramp"
    ROUNDABOUT_ENTER = "RoundaboutEnter"
    ROUNDABOUT_EXIT = "RoundaboutExit"
    ROUNDABOUT_PASS = "RoundaboutPass"
    TURN = "Turn"
    U_TURN = "UTurn"

    __str__ = str.__str__


TypeRouteVehicleTravelStepOrStr: TypeAlias = Annotated[
    TypeRouteVehicleTravelStep | str, open_enum_validator(TypeRouteVehicleTravelStep)
]
