from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IsolineShapeGeometry(SdkBaseModel):
    polygon: Optional[list[list[list[float]]]] = Field(default=UNSET, alias="Polygon")
    """A series of coordinate rings defining the reachable area when Simple geometry format is requested. Each ring is a
    list of [longitude, latitude] coordinate pairs. The first ring defines the outer boundary; subsequent rings define
    holes representing unreachable areas. Polygon and PolylinePolygon are mutually exclusive properties."""

    polyline_polygon: Optional[list[str]] = Field(default=UNSET, alias="PolylinePolygon")
    """An encoded representation of the reachable area when FlexiblePolyline geometry format is requested. Provides a
    compact representation suitable for transmission and storage. The first string defines the outer boundary;
    subsequent strings define holes representing unreachable areas. For more information on polyline encoding, see
    https://github.com/aws-geospatial/polyline. Polygon and PolylinePolygon are mutually exclusive properties."""


class IsolineShapeGeometryDict(TypedDict):
    polygon: NotRequired[list[list[list[float]]]]
    polyline_polygon: NotRequired[list[str]]
