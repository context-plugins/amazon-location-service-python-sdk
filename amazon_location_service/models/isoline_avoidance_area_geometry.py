from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .corridor import Corridor, CorridorDict
from .polyline_corridor import PolylineCorridor, PolylineCorridorDict


class IsolineAvoidanceAreaGeometry(SdkBaseModel):
    bounding_box: Optional[list[float]] = Field(default=UNSET, alias="BoundingBox")
    """A rectangular area defined by its southwest and northeast corners: [min longitude, min latitude, max longitude,
    max latitude]."""

    corridor: Optional[Corridor] = Field(default=UNSET, alias="Corridor")
    polygon: Optional[list[list[list[float]]]] = Field(default=UNSET, alias="Polygon")
    """A polygon defined by a list of coordinate rings. The first ring defines the outer boundary; subsequent rings will
    be ignored."""

    polyline_corridor: Optional[PolylineCorridor] = Field(default=UNSET, alias="PolylineCorridor")
    polyline_polygon: Optional[list[str]] = Field(default=UNSET, alias="PolylinePolygon")
    """A polygon defined by encoded polyline strings. The first string defines the outer boundary; subsequent strings
    will be ignored. For more information on polyline encoding, see https://github.com/aws-geospatial/polyline."""


class IsolineAvoidanceAreaGeometryDict(TypedDict):
    bounding_box: NotRequired[list[float]]
    corridor: NotRequired[CorridorDict]
    polygon: NotRequired[list[list[list[float]]]]
    polyline_corridor: NotRequired[PolylineCorridorDict]
    polyline_polygon: NotRequired[list[str]]
