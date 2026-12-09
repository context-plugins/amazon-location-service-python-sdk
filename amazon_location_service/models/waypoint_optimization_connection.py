from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WaypointOptimizationConnection(SdkBaseModel):
    distance: int = Field(alias="Distance")
    """Distance of the step."""

    from_: str = Field(alias="From")
    """contains the ID of the starting waypoint in this connection."""

    rest_duration: int = Field(alias="RestDuration")
    """Resting time before the driver can continue driving."""

    to: str = Field(alias="To")
    """Contains the ID of the ending waypoint in this connection."""

    travel_duration: int = Field(alias="TravelDuration")
    """Total duration. Unit: seconds"""

    wait_duration: int = Field(alias="WaitDuration")
    """Duration of a wait step. Unit: seconds"""


class WaypointOptimizationConnectionDict(TypedDict):
    distance: int
    from_: str
    rest_duration: int
    to: str
    travel_duration: int
    wait_duration: int
