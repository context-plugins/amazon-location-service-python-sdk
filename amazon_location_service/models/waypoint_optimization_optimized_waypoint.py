from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WaypointOptimizationOptimizedWaypoint(SdkBaseModel):
    arrival_time: Optional[str] = Field(default=UNSET, alias="ArrivalTime")
    """Estimated time of arrival at the destination. Time format:YYYY-MM-DDThh:mm:ss.sssZ |
    YYYY-MM-DDThh:mm:ss.sss+hh:mm Examples: 2020-04-22T17:57:24Z 2020-04-22T17:57:24+02:00"""

    cluster_index: Optional[int] = Field(default=UNSET, alias="ClusterIndex")
    """Index of the cluster the waypoint is associated with. The index is included in the response only if clustering
    was performed while processing the request."""

    departure_time: str = Field(alias="DepartureTime")
    """Estimated time of departure from the origin. Time format:YYYY-MM-DDThh:mm:ss.sssZ | YYYY-MM-DDThh:mm:ss.sss+hh:mm
    Examples: 2020-04-22T17:57:24Z 2020-04-22T17:57:24+02:00"""

    id: str = Field(alias="Id")
    """The waypoint Id."""

    position: list[float] = Field(alias="Position")
    """Position in World Geodetic System (WGS 84) format: [longitude, latitude]."""


class WaypointOptimizationOptimizedWaypointDict(TypedDict):
    arrival_time: NotRequired[str]
    cluster_index: NotRequired[int]
    departure_time: str
    id: str
    position: list[float]
