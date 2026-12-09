from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TravelMode(str, Enum):
    TRANSIT = "Transit"
    TRUCK = "Truck"

    __str__ = str.__str__


TravelModeOrStr: TypeAlias = Annotated[TravelMode | str, open_enum_validator(TravelMode)]
