from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRouteLeg(str, Enum):
    """Type of the leg."""

    FERRY = "Ferry"
    PEDESTRIAN = "Pedestrian"
    VEHICLE = "Vehicle"
    RENTAL = "Rental"
    TAXI = "Taxi"
    TRANSIT = "Transit"

    __str__ = str.__str__


TypeRouteLegOrStr: TypeAlias = Annotated[TypeRouteLeg | str, open_enum_validator(TypeRouteLeg)]
