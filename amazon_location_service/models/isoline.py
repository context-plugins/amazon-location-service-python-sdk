from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .isoline_connection import IsolineConnection, IsolineConnectionDict
from .isoline_shape_geometry import IsolineShapeGeometry, IsolineShapeGeometryDict


class Isoline(SdkBaseModel):
    connections: list[IsolineConnection] = Field(alias="Connections")
    """Lines connecting separate parts of the reachable area that can be reached within the same threshold. These occur
    when areas are reachable but not contiguous, such as when separated by water or unroutable areas. When present,
    these lines represent actual transportation network segments (such as ferry routes or bridges) that connect the
    separated areas."""

    distance_threshold: Optional[int] = Field(default=UNSET, alias="DistanceThreshold")
    """The travel distance in meters used to calculate this isoline, if distance-based thresholds were specified in the
    request."""

    geometries: list[IsolineShapeGeometry] = Field(alias="Geometries")
    """The shapes that define the reachable area, provided in the requested geometry format."""

    time_threshold: Optional[int] = Field(default=UNSET, alias="TimeThreshold")
    """The travel time in seconds used to calculate this isoline, if time-based thresholds were specified in the
    request."""


class IsolineDict(TypedDict):
    connections: list[IsolineConnectionDict]
    distance_threshold: NotRequired[int]
    geometries: list[IsolineShapeGeometryDict]
    time_threshold: NotRequired[int]
