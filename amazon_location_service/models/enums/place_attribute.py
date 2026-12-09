from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlaceAttribute(str, Enum):
    DRIVE_THROUGH = "DriveThrough"

    __str__ = str.__str__


PlaceAttributeOrStr: TypeAlias = Annotated[PlaceAttribute | str, open_enum_validator(PlaceAttribute)]
