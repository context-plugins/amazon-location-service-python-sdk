from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeExit(str, Enum):
    """Type of the step."""

    ARRIVE = "Arrive"
    CONTINUE = "Continue"
    DEPART = "Depart"
    EXIT = "Exit"
    KEEP = "Keep"
    RAMP = "Ramp"
    ROUNDABOUT_ENTER = "RoundaboutEnter"
    ROUNDABOUT_EXIT = "RoundaboutExit"
    ROUNDABOUT_PASS = "RoundaboutPass"
    TURN = "Turn"
    U_TURN = "UTurn"

    __str__ = str.__str__


TypeExitOrStr: TypeAlias = Annotated[TypeExit | str, open_enum_validator(TypeExit)]
