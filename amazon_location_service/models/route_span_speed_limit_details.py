from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RouteSpanSpeedLimitDetails(SdkBaseModel):
    max_speed: Optional[float] = Field(default=UNSET, alias="MaxSpeed")
    """Maximum speed. Unit: kilometers per hour"""

    unlimited: Optional[bool] = Field(default=UNSET, alias="Unlimited")
    """If the span doesn't have a speed limit like the Autobahn."""


class RouteSpanSpeedLimitDetailsDict(TypedDict):
    max_speed: NotRequired[float]
    unlimited: NotRequired[bool]
