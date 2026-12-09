from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WaypointOptimizationAvoidanceAreaGeometry(SdkBaseModel):
    bounding_box: Optional[list[float]] = Field(default=UNSET, alias="BoundingBox")
    """Geometry defined as a bounding box. The first pair represents the X and Y coordinates (longitude and latitude,)
    of the southwest corner of the bounding box; the second pair represents the X and Y coordinates (longitude and
    latitude) of the northeast corner."""


class WaypointOptimizationAvoidanceAreaGeometryDict(TypedDict):
    bounding_box: NotRequired[list[float]]
