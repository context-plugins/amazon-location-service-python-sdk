from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_accessibility_availability_details import (
    RouteAccessibilityAvailabilityDetails,
    RouteAccessibilityAvailabilityDetailsDict,
)


class RouteAccessPointDetails(SdkBaseModel):
    accessibility: Optional[RouteAccessibilityAvailabilityDetails] = Field(default=UNSET, alias="Accessibility")


class RouteAccessPointDetailsDict(TypedDict):
    accessibility: NotRequired[RouteAccessibilityAvailabilityDetailsDict]
