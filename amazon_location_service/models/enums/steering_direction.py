from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SteeringDirection(str, Enum):
    """Steering direction for the step."""

    LEFT = "Left"
    RIGHT = "Right"
    STRAIGHT = "Straight"

    __str__ = str.__str__


SteeringDirectionOrStr: TypeAlias = Annotated[SteeringDirection | str, open_enum_validator(SteeringDirection)]
