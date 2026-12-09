from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TravelStepType(str, Enum):
    """Type of step returned by the response. Default provides basic steps intended for web based applications.
    TurnByTurn provides detailed instructions with more granularity intended for a turn based navigation system. For
    GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions Default does not return any steps."""

    DEFAULT = "Default"
    TURN_BY_TURN = "TurnByTurn"

    __str__ = str.__str__


TravelStepTypeOrStr: TypeAlias = Annotated[TravelStepType | str, open_enum_validator(TravelStepType)]
