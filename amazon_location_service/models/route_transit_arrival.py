from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr
from .route_transit_place import RouteTransitPlace, RouteTransitPlaceDict


class RouteTransitArrival(SdkBaseModel):
    delay: Optional[int] = Field(default=UNSET, alias="Delay")
    """The delay from the scheduled arrival time. Unit: seconds"""

    place: RouteTransitPlace = Field(alias="Place")
    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """The status of the arrival."""

    time: Optional[str] = Field(default=UNSET, alias="Time")
    """The arrival time."""


class RouteTransitArrivalDict(TypedDict):
    delay: NotRequired[int]
    place: RouteTransitPlaceDict
    status: NotRequired[StatusOrStr]
    time: NotRequired[str]
