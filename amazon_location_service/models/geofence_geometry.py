from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .circle import Circle, CircleDict


class GeofenceGeometry(SdkBaseModel):
    polygon: Optional[list[list[list[float]]]] = Field(default=UNSET, alias="Polygon")
    """A Polygon is a list of up to 250 linear rings which represent the shape of a geofence. This list must include 1
    exterior ring (representing the outer perimeter of the geofence), and can optionally include up to 249 interior
    rings (representing polygonal spaces within the perimeter, which are excluded from the geofence area). A linear ring
    is an array of 4 or more vertices, where the first and last vertex are the same (to form a closed boundary). Each
    vertex is a 2-dimensional point represented as an array of doubles of length 2: [longitude, latitude]. Each linear
    ring is represented as an arra"""

    circle: Optional[Circle] = Field(default=UNSET, alias="Circle")
    geobuf: Optional[str] = Field(default=UNSET, alias="Geobuf")
    """Geobuf is a compact binary encoding for geographic data that provides lossless compression of GeoJSON polygons.
    The Geobuf must be Base64-encoded. This parameter can contain a Geobuf-encoded GeoJSON geometry object of type
    Polygon OR MultiPolygon. For more information and specific configuration requirements for these object types, see
    Polygon and MultiPolygon. The following limitations apply specifically to geometries defined using the Geobuf
    parameter, and supercede the corresponding limitations of the Polygon and MultiPolygon parameters: A Polygon in
    Geobuf format can have up to 25,000 rings"""

    multi_polygon: Optional[list[list[list[list[float]]]]] = Field(default=UNSET, alias="MultiPolygon")
    """A MultiPolygon is a list of up to 250 Polygon elements which represent the shape of a geofence. The Polygon
    components of a MultiPolygon geometry can define separate geographical areas that are considered part of the same
    geofence, perimeters of larger exterior areas with smaller interior spaces that are excluded from the geofence, or
    some combination of these use cases to form complex geofence boundaries. For more information and specific
    configuration requirements for the Polygon components that form a MultiPolygon, see Polygon. The following
    additional requirements and limitations apply to"""


class GeofenceGeometryDict(TypedDict):
    polygon: NotRequired[list[list[list[float]]]]
    circle: NotRequired[CircleDict]
    geobuf: NotRequired[str]
    multi_polygon: NotRequired[list[list[list[list[float]]]]]
