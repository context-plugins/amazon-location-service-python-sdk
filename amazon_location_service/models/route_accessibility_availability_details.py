from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.wheelchair import WheelchairOrStr


class RouteAccessibilityAvailabilityDetails(SdkBaseModel):
    wheelchair: Optional[WheelchairOrStr] = Field(default=UNSET, alias="Wheelchair")
    """Wheelchair accessibility status."""


class RouteAccessibilityAvailabilityDetailsDict(TypedDict):
    wheelchair: NotRequired[WheelchairOrStr]
