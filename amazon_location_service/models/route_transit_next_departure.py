from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_variant_kyniaq import StatusVariantKyniaqOrStr
from .route_transit_transport_mode_details import RouteTransitTransportModeDetails, RouteTransitTransportModeDetailsDict


class RouteTransitNextDeparture(SdkBaseModel):
    delay: Optional[int] = Field(default=UNSET, alias="Delay")
    """The delay from the scheduled departure time. Unit: seconds"""

    platform_name: Optional[str] = Field(default=UNSET, alias="PlatformName")
    """Platform name or number for the departure."""

    status: Optional[StatusVariantKyniaqOrStr] = Field(default=UNSET, alias="Status")
    """The status of the departure."""

    time: str = Field(alias="Time")
    """The departure time."""

    transport: Optional[RouteTransitTransportModeDetails] = Field(default=UNSET, alias="Transport")


class RouteTransitNextDepartureDict(TypedDict):
    delay: NotRequired[int]
    platform_name: NotRequired[str]
    status: NotRequired[StatusVariantKyniaqOrStr]
    time: str
    transport: NotRequired[RouteTransitTransportModeDetailsDict]
