from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .corridor import Corridor, CorridorDict
from .polyline_corridor import PolylineCorridor, PolylineCorridorDict


class RouteAvoidanceAreaGeometry(SdkBaseModel):
    corridor: Optional[Corridor] = Field(default=UNSET, alias="Corridor")
    bounding_box: Optional[list[float]] = Field(default=UNSET, alias="BoundingBox")
    """Geometry defined as a bounding box. The first pair represents the X and Y coordinates (longitude and latitude,)
    of the southwest corner of the bounding box; the second pair represents the X and Y coordinates (longitude and
    latitude) of the northeast corner."""

    polygon: Optional[list[list[list[float]]]] = Field(default=UNSET, alias="Polygon")
    """Geometry defined as a polygon with only one linear ring."""

    polyline_corridor: Optional[PolylineCorridor] = Field(default=UNSET, alias="PolylineCorridor")
    polyline_polygon: Optional[list[str]] = Field(default=UNSET, alias="PolylinePolygon")
    """A list of Isoline PolylinePolygon, for each isoline PolylinePolygon, it contains PolylinePolygon of the first
    linear ring (the outer ring) and from 2nd item to the last item (the inner rings). For more information on polyline
    encoding, see https://github.com/aws-geospatial/polyline."""


class RouteAvoidanceAreaGeometryDict(TypedDict):
    corridor: NotRequired[CorridorDict]
    bounding_box: NotRequired[list[float]]
    polygon: NotRequired[list[list[list[float]]]]
    polyline_corridor: NotRequired[PolylineCorridorDict]
    polyline_polygon: NotRequired[list[str]]
