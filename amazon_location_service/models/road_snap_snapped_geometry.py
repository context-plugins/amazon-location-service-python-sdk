from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RoadSnapSnappedGeometry(SdkBaseModel):
    line_string: Optional[list[list[float]]] = Field(default=UNSET, alias="LineString")
    """An ordered list of positions used to plot a route on a map. LineString and Polyline are mutually exclusive
    properties."""

    polyline: Optional[str] = Field(default=UNSET, alias="Polyline")
    """An ordered list of positions used to plot a route on a map in a lossy compression format. LineString and Polyline
    are mutually exclusive properties."""


class RoadSnapSnappedGeometryDict(TypedDict):
    line_string: NotRequired[list[list[float]]]
    polyline: NotRequired[str]
