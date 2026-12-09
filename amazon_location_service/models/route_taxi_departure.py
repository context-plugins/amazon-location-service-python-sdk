from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_taxi_place import RouteTaxiPlace, RouteTaxiPlaceDict


class RouteTaxiDeparture(SdkBaseModel):
    place: RouteTaxiPlace = Field(alias="Place")
    time: Optional[str] = Field(default=UNSET, alias="Time")
    """The departure time."""


class RouteTaxiDepartureDict(TypedDict):
    place: RouteTaxiPlaceDict
    time: NotRequired[str]
