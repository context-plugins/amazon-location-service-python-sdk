from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_route_taxi_place import TypeRouteTaxiPlaceOrStr
from .route_access_point_details import RouteAccessPointDetails, RouteAccessPointDetailsDict
from .route_station_details import RouteStationDetails, RouteStationDetailsDict


class RouteTaxiPlace(SdkBaseModel):
    access_point_details: Optional[RouteAccessPointDetails] = Field(default=UNSET, alias="AccessPointDetails")
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the place."""

    original_position: Optional[list[float]] = Field(default=UNSET, alias="OriginalPosition")
    """Position provided in the request."""

    position: list[float] = Field(alias="Position")
    """Position in World Geodetic System (WGS 84) format: [longitude, latitude]."""

    station_details: Optional[RouteStationDetails] = Field(default=UNSET, alias="StationDetails")
    type_: Optional[TypeRouteTaxiPlaceOrStr] = Field(default=UNSET, alias="Type")
    """The type of the place."""

    waypoint_index: Optional[int] = Field(default=UNSET, alias="WaypointIndex")
    """Index of the waypoint in the request."""


class RouteTaxiPlaceDict(TypedDict):
    access_point_details: NotRequired[RouteAccessPointDetailsDict]
    name: NotRequired[str]
    original_position: NotRequired[list[float]]
    position: list[float]
    station_details: NotRequired[RouteStationDetailsDict]
    type_: NotRequired[TypeRouteTaxiPlaceOrStr]
    waypoint_index: NotRequired[int]
