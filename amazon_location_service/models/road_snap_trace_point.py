from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RoadSnapTracePoint(SdkBaseModel):
    heading: Optional[float] = Field(default=UNSET, alias="Heading")
    """GPS Heading at the position."""

    position: list[float] = Field(alias="Position")
    """Position in World Geodetic System (WGS 84) format: [longitude, latitude]."""

    speed: Optional[float] = Field(default=UNSET, alias="Speed")
    """Speed at the specified trace point . Unit: kilometers per hour"""

    timestamp: Optional[str] = Field(default=UNSET, alias="Timestamp")
    """Timestamp of the event."""


class RoadSnapTracePointDict(TypedDict):
    heading: NotRequired[float]
    position: list[float]
    speed: NotRequired[float]
    timestamp: NotRequired[str]
