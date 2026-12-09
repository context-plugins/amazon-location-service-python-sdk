from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TravelModeV2RoutesRequest(str, Enum):
    """Specifies the mode of transport when calculating a route. Used in estimating the speed of travel and road
    compatibility. For GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions support only Car, Pedestrian, and
    Scooter values. Default value: Car"""

    CAR = "Car"
    PEDESTRIAN = "Pedestrian"
    SCOOTER = "Scooter"
    TRUCK = "Truck"
    INTERMODAL = "Intermodal"
    TRANSIT = "Transit"

    __str__ = str.__str__


TravelModeV2RoutesRequestOrStr: TypeAlias = Annotated[
    TravelModeV2RoutesRequest | str, open_enum_validator(TravelModeV2RoutesRequest)
]
