from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TruckType(str, Enum):
    """The type of truck: LightTruck for smaller delivery vehicles, StraightTruck for rigid body trucks, or Tractor for
    tractor-trailer combinations."""

    LIGHT_TRUCK = "LightTruck"
    STRAIGHT_TRUCK = "StraightTruck"
    TRACTOR = "Tractor"

    __str__ = str.__str__


TruckTypeOrStr: TypeAlias = Annotated[TruckType | str, open_enum_validator(TruckType)]
