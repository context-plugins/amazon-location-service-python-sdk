from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeRouteTransitTransportModeDetails(str, Enum):
    """Mode of the transit transport."""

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


ModeRouteTransitTransportModeDetailsOrStr: TypeAlias = Annotated[
    ModeRouteTransitTransportModeDetails | str, open_enum_validator(ModeRouteTransitTransportModeDetails)
]
