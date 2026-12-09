from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.side_of_street import SideOfStreetOrStr
from .enums.type_access_point import TypeAccessPointOrStr
from .route_access_point_details import RouteAccessPointDetails, RouteAccessPointDetailsDict
from .route_station_details import RouteStationDetails, RouteStationDetailsDict


class RoutePedestrianPlace(SdkBaseModel):
    access_point_details: Optional[RouteAccessPointDetails] = Field(default=UNSET, alias="AccessPointDetails")
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the place."""

    original_position: Optional[list[float]] = Field(default=UNSET, alias="OriginalPosition")
    """Position provided in the request."""

    position: list[float] = Field(alias="Position")
    """Position in World Geodetic System (WGS 84) format: [longitude, latitude]."""

    side_of_street: Optional[SideOfStreetOrStr] = Field(default=UNSET, alias="SideOfStreet")
    """Options to configure matching the provided position to a side of the street."""

    station_details: Optional[RouteStationDetails] = Field(default=UNSET, alias="StationDetails")
    type_: Optional[TypeAccessPointOrStr] = Field(default=UNSET, alias="Type")
    """The type of the place."""

    waypoint_index: Optional[int] = Field(default=UNSET, alias="WaypointIndex")
    """Index of the waypoint in the request."""


class RoutePedestrianPlaceDict(TypedDict):
    access_point_details: NotRequired[RouteAccessPointDetailsDict]
    name: NotRequired[str]
    original_position: NotRequired[list[float]]
    position: list[float]
    side_of_street: NotRequired[SideOfStreetOrStr]
    station_details: NotRequired[RouteStationDetailsDict]
    type_: NotRequired[TypeAccessPointOrStr]
    waypoint_index: NotRequired[int]
