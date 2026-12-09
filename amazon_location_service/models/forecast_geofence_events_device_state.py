from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ForecastGeofenceEventsDeviceState(SdkBaseModel):
    position: list[float] = Field(alias="Position")
    """The device's position."""

    speed: Optional[float] = Field(default=UNSET, alias="Speed")
    """The device's speed."""


class ForecastGeofenceEventsDeviceStateDict(TypedDict):
    position: list[float]
    speed: NotRequired[float]
