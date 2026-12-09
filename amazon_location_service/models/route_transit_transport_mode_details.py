from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mode_route_transit_transport_mode_details import ModeRouteTransitTransportModeDetailsOrStr
from .route_accessibility_availability_details import (
    RouteAccessibilityAvailabilityDetails,
    RouteAccessibilityAvailabilityDetailsDict,
)


class RouteTransitTransportModeDetails(SdkBaseModel):
    accessibility: Optional[RouteAccessibilityAvailabilityDetails] = Field(default=UNSET, alias="Accessibility")
    color: Optional[str] = Field(default=UNSET, alias="Color")
    """Color of the transport polyline and background for the transport name."""

    headsign: Optional[str] = Field(default=UNSET, alias="Headsign")
    """Transit route headsign."""

    long_route_name: Optional[str] = Field(default=UNSET, alias="LongRouteName")
    """Long name of the transit route."""

    mode: ModeRouteTransitTransportModeDetailsOrStr = Field(alias="Mode")
    """Mode of the transit transport."""

    route_name: Optional[str] = Field(default=UNSET, alias="RouteName")
    """Transit route name."""

    short_route_name: Optional[str] = Field(default=UNSET, alias="ShortRouteName")
    """Short name of the transit route."""

    text_color: Optional[str] = Field(default=UNSET, alias="TextColor")
    """Color of the transport name text."""


class RouteTransitTransportModeDetailsDict(TypedDict):
    accessibility: NotRequired[RouteAccessibilityAvailabilityDetailsDict]
    color: NotRequired[str]
    headsign: NotRequired[str]
    long_route_name: NotRequired[str]
    mode: ModeRouteTransitTransportModeDetailsOrStr
    route_name: NotRequired[str]
    short_route_name: NotRequired[str]
    text_color: NotRequired[str]
