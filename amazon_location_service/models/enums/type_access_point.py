from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAccessPoint(str, Enum):
    """The type of the place."""

    ACCESS_POINT = "AccessPoint"
    DOCKING_STATION = "DockingStation"
    PARKING_LOT = "ParkingLot"
    STATION = "Station"

    __str__ = str.__str__


TypeAccessPointOrStr: TypeAlias = Annotated[TypeAccessPoint | str, open_enum_validator(TypeAccessPoint)]
