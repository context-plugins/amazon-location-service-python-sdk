from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_ferry_place import RouteFerryPlace, RouteFerryPlaceDict


class RouteFerryArrival(SdkBaseModel):
    place: RouteFerryPlace = Field(alias="Place")
    time: Optional[str] = Field(default=UNSET, alias="Time")
    """The arrival time."""


class RouteFerryArrivalDict(TypedDict):
    place: RouteFerryPlaceDict
    time: NotRequired[str]
