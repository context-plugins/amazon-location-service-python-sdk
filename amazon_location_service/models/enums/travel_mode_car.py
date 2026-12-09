from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TravelModeCar(str, Enum):
    """Indicates the mode of mobility used by the end user. This is used to improve the relevance of search results.
    Valid values are Car, Scooter, and Truck."""

    CAR = "Car"
    SCOOTER = "Scooter"
    TRUCK = "Truck"

    __str__ = str.__str__


TravelModeCarOrStr: TypeAlias = Annotated[TravelModeCar | str, open_enum_validator(TravelModeCar)]
