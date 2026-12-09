from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IsolineConnectionGeometry(SdkBaseModel):
    line_string: Optional[list[list[float]]] = Field(default=UNSET, alias="LineString")
    """A series of [longitude, latitude] coordinate pairs defining the connection path when Simple geometry format is
    requested. These coordinates can be directly used as the coordinates array in a GeoJSON LineString without
    transformation. LineString and Polyline are mutually exclusive properties."""

    polyline: Optional[str] = Field(default=UNSET, alias="Polyline")
    """An encoded representation of the connection path when FlexiblePolyline geometry format is requested. This
    provides a more compact representation suitable for transmission and storage. To convert to GeoJSON, first decode to
    obtain coordinate pairs, then use those coordinates as the coordinates array in a GeoJSON LineString. LineString and
    Polyline are mutually exclusive properties."""


class IsolineConnectionGeometryDict(TypedDict):
    line_string: NotRequired[list[list[float]]]
    polyline: NotRequired[str]
