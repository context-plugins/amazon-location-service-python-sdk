from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .waypoint_optimization_avoidance_area_geometry import (
    WaypointOptimizationAvoidanceAreaGeometry,
    WaypointOptimizationAvoidanceAreaGeometryDict,
)


class WaypointOptimizationAvoidanceArea(SdkBaseModel):
    geometry: WaypointOptimizationAvoidanceAreaGeometry = Field(alias="Geometry")


class WaypointOptimizationAvoidanceAreaDict(TypedDict):
    geometry: WaypointOptimizationAvoidanceAreaGeometryDict
