from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_variant_kyniaq import StatusVariantKyniaqOrStr
from .route_transit_place import RouteTransitPlace, RouteTransitPlaceDict


class RouteTransitDeparture(SdkBaseModel):
    delay: Optional[int] = Field(default=UNSET, alias="Delay")
    """The delay from the scheduled departure time. Unit: seconds"""

    place: RouteTransitPlace = Field(alias="Place")
    status: Optional[StatusVariantKyniaqOrStr] = Field(default=UNSET, alias="Status")
    """The status of the departure."""

    time: Optional[str] = Field(default=UNSET, alias="Time")
    """The departure time."""


class RouteTransitDepartureDict(TypedDict):
    delay: NotRequired[int]
    place: RouteTransitPlaceDict
    status: NotRequired[StatusVariantKyniaqOrStr]
    time: NotRequired[str]
