from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_point import AccessPoint, AccessPointDict
from .address import Address, AddressDict


class Intersection(SdkBaseModel):
    place_id: str = Field(alias="PlaceId")
    """The PlaceId of the place result."""

    title: str = Field(alias="Title")
    """The localized display name of this result item based on request parameter language."""

    address: Optional[Address] = Field(default=UNSET, alias="Address")
    position: Optional[list[float]] = Field(default=UNSET, alias="Position")
    """The position in World Geodetic System (WGS 84) format: [longitude, latitude]."""

    distance: Optional[int] = Field(default=UNSET, alias="Distance")
    """The distance in meters from the QueryPosition."""

    route_distance: Optional[int] = Field(default=UNSET, alias="RouteDistance")
    """The distance from the routing position of the nearby address to the street result."""

    map_view: Optional[list[float]] = Field(default=UNSET, alias="MapView")
    """The bounding box enclosing the geometric shape (area or line) that an individual result covers. The bounding box
    formed is defined as a set of four coordinates: [{westward lng}, {southern lat}, {eastward lng}, {northern lat}]"""

    access_points: Optional[list[AccessPoint]] = Field(default=UNSET, alias="AccessPoints")
    """Position of the access point in World Geodetic System (WGS 84) format: [longitude, latitude]."""


class IntersectionDict(TypedDict):
    place_id: str
    title: str
    address: NotRequired[AddressDict]
    position: NotRequired[list[float]]
    distance: NotRequired[int]
    route_distance: NotRequired[int]
    map_view: NotRequired[list[float]]
    access_points: NotRequired[list[AccessPointDict]]
