from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .geo_routes_circle import GeoRoutesCircle, GeoRoutesCircleDict
from .route_matrix_auto_circle import RouteMatrixAutoCircle, RouteMatrixAutoCircleDict


class RouteMatrixBoundaryGeometry(SdkBaseModel):
    auto_circle: Optional[RouteMatrixAutoCircle] = Field(default=UNSET, alias="AutoCircle")
    circle: Optional[GeoRoutesCircle] = Field(default=UNSET, alias="Circle")
    bounding_box: Optional[list[float]] = Field(default=UNSET, alias="BoundingBox")
    """Geometry defined as a bounding box. The first pair represents the X and Y coordinates (longitude and latitude,)
    of the southwest corner of the bounding box; the second pair represents the X and Y coordinates (longitude and
    latitude) of the northeast corner. Diagonal distance of the bounding box must be less than or equal to 400,000
    meters."""

    polygon: Optional[list[list[list[float]]]] = Field(default=UNSET, alias="Polygon")
    """Geometry defined as a polygon with only one linear ring. A linear ring is a closed sequence of four or more
    coordinates. The first and last coordinates are the same, forming a closed boundary. Each coordinate is a position
    in [longitude, latitude] format. The structure is an array of linear rings (only 1 allowed). Each linear ring is an
    array of coordinates (minimum 4), and each coordinate is an array of two doubles [longitude, latitude]. Maximum
    distance between any two vertices must be less than or equal to 400,000 meters."""


class RouteMatrixBoundaryGeometryDict(TypedDict):
    auto_circle: NotRequired[RouteMatrixAutoCircleDict]
    circle: NotRequired[GeoRoutesCircleDict]
    bounding_box: NotRequired[list[float]]
    polygon: NotRequired[list[list[list[float]]]]
