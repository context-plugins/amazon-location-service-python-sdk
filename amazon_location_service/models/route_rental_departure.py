from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_rental_place import RouteRentalPlace, RouteRentalPlaceDict


class RouteRentalDeparture(SdkBaseModel):
    place: RouteRentalPlace = Field(alias="Place")
    time: Optional[str] = Field(default=UNSET, alias="Time")
    """The departure time."""


class RouteRentalDepartureDict(TypedDict):
    place: RouteRentalPlaceDict
    time: NotRequired[str]
