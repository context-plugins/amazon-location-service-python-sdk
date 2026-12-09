from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_rental_place import RouteRentalPlace, RouteRentalPlaceDict


class RouteRentalArrival(SdkBaseModel):
    place: RouteRentalPlace = Field(alias="Place")
    time: Optional[str] = Field(default=UNSET, alias="Time")
    """The arrival time."""


class RouteRentalArrivalDict(TypedDict):
    place: RouteRentalPlaceDict
    time: NotRequired[str]
