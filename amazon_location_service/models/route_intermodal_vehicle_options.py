from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.allowed_mode import AllowedModeOrStr
from .enums.enabled_for import EnabledForOrStr
from .enums.excluded_mode import ExcludedModeOrStr


class RouteIntermodalVehicleOptions(SdkBaseModel):
    allowed_modes: Optional[list[AllowedModeOrStr]] = Field(default=UNSET, alias="AllowedModes")
    """Allowed vehicle transport modes when calculating the route. By default, all transport modes are allowed. Cannot
    be used together with ExcludedModes."""

    enabled_for: Optional[list[EnabledForOrStr]] = Field(default=UNSET, alias="EnabledFor")
    """Specifies the portion of the route for which this leg type is enabled. By default, the leg type is enabled for
    all legs. Valid values: FirstLeg - Enable this leg type for the first non-pedestrian leg of the route. LastLeg -
    Enable this leg type for the last non-pedestrian leg of the route. EntireRoute - Enable this leg type for the entire
    route. None - Disable this leg type entirely."""

    excluded_modes: Optional[list[ExcludedModeOrStr]] = Field(default=UNSET, alias="ExcludedModes")
    """Excluded vehicle transport modes when calculating the route. By default, all transport modes are allowed. Cannot
    be used together with AllowedModes."""


class RouteIntermodalVehicleOptionsDict(TypedDict):
    allowed_modes: NotRequired[list[AllowedModeOrStr]]
    enabled_for: NotRequired[list[EnabledForOrStr]]
    excluded_modes: NotRequired[list[ExcludedModeOrStr]]
