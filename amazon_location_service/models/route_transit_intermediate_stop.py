from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute import AttributeOrStr
from .route_transit_departure import RouteTransitDeparture, RouteTransitDepartureDict
from .route_transit_transport_mode_details import RouteTransitTransportModeDetails, RouteTransitTransportModeDetailsDict


class RouteTransitIntermediateStop(SdkBaseModel):
    attributes: Optional[list[AttributeOrStr]] = Field(default=UNSET, alias="Attributes")
    """Attributes of the intermediate stop."""

    departure: RouteTransitDeparture = Field(alias="Departure")
    duration: int = Field(alias="Duration")
    """Duration of the stop. Unit: seconds"""

    geometry_offset: Optional[int] = Field(default=UNSET, alias="GeometryOffset")
    """Offset in the leg geometry corresponding to the start of this stop."""

    transport: Optional[RouteTransitTransportModeDetails] = Field(default=UNSET, alias="Transport")


class RouteTransitIntermediateStopDict(TypedDict):
    attributes: NotRequired[list[AttributeOrStr]]
    departure: RouteTransitDepartureDict
    duration: int
    geometry_offset: NotRequired[int]
    transport: NotRequired[RouteTransitTransportModeDetailsDict]
