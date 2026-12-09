from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TravelModeAmazonLocationServiceRoutesApi(str, Enum):
    """Specifies the mode of transport when calculating a route. Used in estimating the speed of travel and road
    compatibility. Default value: Car"""

    CAR = "Car"
    FERRY = "Ferry"
    PEDESTRIAN = "Pedestrian"
    SCOOTER = "Scooter"
    TRUCK = "Truck"
    CAR_SHUTTLE_TRAIN = "CarShuttleTrain"
    AERIAL_TRAMWAY = "AerialTramway"
    AIRPLANE = "Airplane"
    BUS = "Bus"
    BUS_RAPID_TRANSIT = "BusRapidTransit"
    CITY_TRAIN = "CityTrain"
    FUNICULAR_RAILWAY = "FunicularRailway"
    HIGH_SPEED_TRAIN = "HighSpeedTrain"
    INTERCITY_TRAIN = "IntercityTrain"
    INTERREGIONAL_TRAIN = "InterregionalTrain"
    LIGHT_RAIL = "LightRail"
    MONORAIL = "Monorail"
    PRIVATE_BUS = "PrivateBus"
    REGIONAL_TRAIN = "RegionalTrain"
    SUBWAY = "Subway"

    __str__ = str.__str__


TravelModeAmazonLocationServiceRoutesApiOrStr: TypeAlias = Annotated[
    TravelModeAmazonLocationServiceRoutesApi | str, open_enum_validator(TravelModeAmazonLocationServiceRoutesApi)
]
