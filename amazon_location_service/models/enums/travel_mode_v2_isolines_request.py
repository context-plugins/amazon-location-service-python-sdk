from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TravelModeV2IsolinesRequest(str, Enum):
    """The mode of transportation to use for calculations. This affects which road types or features can be used,
    estimated speed, and the traffic levels that are applied. Car—Standard passenger vehicle routing using roads
    accessible to cars Pedestrian—Walking routes using pedestrian paths, sidewalks, and crossings Scooter—Light
    two-wheeled vehicle routing using roads and paths accessible to scooters Truck—Commercial truck routing considering
    vehicle dimensions, weight restrictions, and hazardous material regulations The mode Scooter also applies to
    motorcycles; set this to Scooter when calculating i"""

    CAR = "Car"
    PEDESTRIAN = "Pedestrian"
    SCOOTER = "Scooter"
    TRUCK = "Truck"

    __str__ = str.__str__


TravelModeV2IsolinesRequestOrStr: TypeAlias = Annotated[
    TravelModeV2IsolinesRequest | str, open_enum_validator(TravelModeV2IsolinesRequest)
]
