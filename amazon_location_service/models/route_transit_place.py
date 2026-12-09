from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_route_transit_place import TypeRouteTransitPlaceOrStr
from .route_station_details import RouteStationDetails, RouteStationDetailsDict


class RouteTransitPlace(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the place."""

    original_position: Optional[list[float]] = Field(default=UNSET, alias="OriginalPosition")
    """Position provided in the request."""

    position: list[float] = Field(alias="Position")
    """Position in World Geodetic System (WGS 84) format: [longitude, latitude]."""

    station_details: Optional[RouteStationDetails] = Field(default=UNSET, alias="StationDetails")
    type_: Optional[TypeRouteTransitPlaceOrStr] = Field(default=UNSET, alias="Type")
    """The type of the place."""

    waypoint_index: Optional[int] = Field(default=UNSET, alias="WaypointIndex")
    """Index of the waypoint in the request."""


class RouteTransitPlaceDict(TypedDict):
    name: NotRequired[str]
    original_position: NotRequired[list[float]]
    position: list[float]
    station_details: NotRequired[RouteStationDetailsDict]
    type_: NotRequired[TypeRouteTransitPlaceOrStr]
    waypoint_index: NotRequired[int]
