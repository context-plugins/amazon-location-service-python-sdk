from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TruckTypeWaypointOptimizationTruckOptions(str, Enum):
    """The type of truck: LightTruck for smaller delivery vehicles, StraightTruck for rigid body trucks, or Tractor for
    tractor-trailer combinations."""

    STRAIGHT_TRUCK = "StraightTruck"
    TRACTOR = "Tractor"

    __str__ = str.__str__


TruckTypeWaypointOptimizationTruckOptionsOrStr: TypeAlias = Annotated[
    TruckTypeWaypointOptimizationTruckOptions | str, open_enum_validator(TruckTypeWaypointOptimizationTruckOptions)
]
