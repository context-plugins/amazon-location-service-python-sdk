from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .isoline_connection_geometry import IsolineConnectionGeometry, IsolineConnectionGeometryDict


class IsolineConnection(SdkBaseModel):
    from_polygon_index: int = Field(alias="FromPolygonIndex")
    """The index of the starting polygon in the isoline's Geometries list."""

    geometry: IsolineConnectionGeometry = Field(alias="Geometry")
    to_polygon_index: int = Field(alias="ToPolygonIndex")
    """The index of the ending polygon in the isoline's Geometries list."""


class IsolineConnectionDict(TypedDict):
    from_polygon_index: int
    geometry: IsolineConnectionGeometryDict
    to_polygon_index: int
