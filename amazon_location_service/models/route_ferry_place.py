from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RouteFerryPlace(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the place."""

    original_position: Optional[list[float]] = Field(default=UNSET, alias="OriginalPosition")
    """Position provided in the request."""

    position: list[float] = Field(alias="Position")
    """Position in World Geodetic System (WGS 84) format: [longitude, latitude]."""

    waypoint_index: Optional[int] = Field(default=UNSET, alias="WaypointIndex")
    """Index of the waypoint in the request."""


class RouteFerryPlaceDict(TypedDict):
    name: NotRequired[str]
    original_position: NotRequired[list[float]]
    position: list[float]
    waypoint_index: NotRequired[int]
