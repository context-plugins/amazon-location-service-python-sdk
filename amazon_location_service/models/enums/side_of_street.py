from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SideOfStreet(str, Enum):
    """Options to configure matching the provided position to a side of the street."""

    LEFT = "Left"
    RIGHT = "Right"

    __str__ = str.__str__


SideOfStreetOrStr: TypeAlias = Annotated[SideOfStreet | str, open_enum_validator(SideOfStreet)]
