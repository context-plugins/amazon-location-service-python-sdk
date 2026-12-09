from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TravelModeCarPedestrian(str, Enum):
    """Specifies the mode of transport when calculating a route. Used in estimating the speed of travel and road
    compatibility. Default value: Car"""

    CAR = "Car"
    PEDESTRIAN = "Pedestrian"
    SCOOTER = "Scooter"
    TRUCK = "Truck"

    __str__ = str.__str__


TravelModeCarPedestrianOrStr: TypeAlias = Annotated[
    TravelModeCarPedestrian | str, open_enum_validator(TravelModeCarPedestrian)
]
