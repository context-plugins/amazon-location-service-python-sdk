from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeAmazonLocationServiceRoutesApi(str, Enum):
    """Code corresponding to the issue."""

    MAIN_LANGUAGE_NOT_FOUND = "MainLanguageNotFound"
    OTHER = "Other"
    TRAVEL_TIME_EXCEEDS_DRIVER_WORK_HOURS = "TravelTimeExceedsDriverWorkHours"
    TRANSIT_DATA_UNAVAILABLE = "TransitDataUnavailable"
    TRANSIT_ROUTE_UNAVAILABLE = "TransitRouteUnavailable"
    NO_TRANSIT_STATIONS_FOUND = "NoTransitStationsFound"

    __str__ = str.__str__


CodeAmazonLocationServiceRoutesApiOrStr: TypeAlias = Annotated[
    CodeAmazonLocationServiceRoutesApi | str, open_enum_validator(CodeAmazonLocationServiceRoutesApi)
]
