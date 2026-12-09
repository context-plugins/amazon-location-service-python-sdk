from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.accessibility_attribute import AccessibilityAttributeOrStr
from .enums.allowed_mode_aerial_tramway import AllowedModeAerialTramwayOrStr
from .enums.excluded_mode_aerial_tramway import ExcludedModeAerialTramwayOrStr
from .route_transit_pedestrian_options import RouteTransitPedestrianOptions, RouteTransitPedestrianOptionsDict


class RouteTransitOptions(SdkBaseModel):
    accessibility_attributes: Optional[list[AccessibilityAttributeOrStr]] = Field(
        default=UNSET, alias="AccessibilityAttributes"
    )
    """Accessibility attributes to consider when calculating the route."""

    allowed_modes: Optional[list[AllowedModeAerialTramwayOrStr]] = Field(default=UNSET, alias="AllowedModes")
    """Allowed transit transport modes when calculating the route. By default, all transport modes are allowed. Cannot
    be used together with ExcludedModes."""

    excluded_modes: Optional[list[ExcludedModeAerialTramwayOrStr]] = Field(default=UNSET, alias="ExcludedModes")
    """Excluded transit transport modes when calculating the route. By default, all transport modes are allowed. Cannot
    be used together with AllowedModes."""

    max_transfers: Optional[int] = Field(default=UNSET, alias="MaxTransfers")
    """Maximum number of transfers allowed when calculating the route."""

    pedestrian: Optional[RouteTransitPedestrianOptions] = Field(default=UNSET, alias="Pedestrian")


class RouteTransitOptionsDict(TypedDict):
    accessibility_attributes: NotRequired[list[AccessibilityAttributeOrStr]]
    allowed_modes: NotRequired[list[AllowedModeAerialTramwayOrStr]]
    excluded_modes: NotRequired[list[ExcludedModeAerialTramwayOrStr]]
    max_transfers: NotRequired[int]
    pedestrian: NotRequired[RouteTransitPedestrianOptionsDict]
