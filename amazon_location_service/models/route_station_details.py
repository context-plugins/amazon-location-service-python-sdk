from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_accessibility_availability_details import (
    RouteAccessibilityAvailabilityDetails,
    RouteAccessibilityAvailabilityDetailsDict,
)


class RouteStationDetails(SdkBaseModel):
    accessibility: Optional[RouteAccessibilityAvailabilityDetails] = Field(default=UNSET, alias="Accessibility")
    platform_name: Optional[str] = Field(default=UNSET, alias="PlatformName")
    """Platform name or number."""

    short_name: Optional[str] = Field(default=UNSET, alias="ShortName")
    """Short text or a number that identifies the station."""


class RouteStationDetailsDict(TypedDict):
    accessibility: NotRequired[RouteAccessibilityAvailabilityDetailsDict]
    platform_name: NotRequired[str]
    short_name: NotRequired[str]
