from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExcludedModeAerialTramway(str, Enum):
    AERIAL_TRAMWAY = "AerialTramway"
    AIRPLANE = "Airplane"
    ALL = "All"
    BUS = "Bus"
    BUS_RAPID_TRANSIT = "BusRapidTransit"
    CITY_TRAIN = "CityTrain"
    FERRY = "Ferry"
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


ExcludedModeAerialTramwayOrStr: TypeAlias = Annotated[
    ExcludedModeAerialTramway | str, open_enum_validator(ExcludedModeAerialTramway)
]
