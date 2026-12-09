from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_ferry_place import RouteFerryPlace, RouteFerryPlaceDict


class RouteFerryDeparture(SdkBaseModel):
    place: RouteFerryPlace = Field(alias="Place")
    time: Optional[str] = Field(default=UNSET, alias="Time")
    """The departure time."""


class RouteFerryDepartureDict(TypedDict):
    place: RouteFerryPlaceDict
    time: NotRequired[str]
