from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .waypoint_optimization_connection import WaypointOptimizationConnection, WaypointOptimizationConnectionDict
from .waypoint_optimization_impeding_waypoint import (
    WaypointOptimizationImpedingWaypoint,
    WaypointOptimizationImpedingWaypointDict,
)
from .waypoint_optimization_optimized_waypoint import (
    WaypointOptimizationOptimizedWaypoint,
    WaypointOptimizationOptimizedWaypointDict,
)
from .waypoint_optimization_time_breakdown import (
    WaypointOptimizationTimeBreakdown,
    WaypointOptimizationTimeBreakdownDict,
)


class OptimizeWaypointsResponse(SdkBaseModel):
    connections: list[WaypointOptimizationConnection] = Field(alias="Connections")
    """Details about the connection from one waypoint to the next, within the optimized sequence."""

    distance: int = Field(alias="Distance")
    """Overall distance to travel the whole sequence."""

    duration: int = Field(alias="Duration")
    """Overall duration to travel the whole sequence. Unit: seconds"""

    impeding_waypoints: list[WaypointOptimizationImpedingWaypoint] = Field(alias="ImpedingWaypoints")
    """Returns waypoints that caused the optimization problem to fail, and the constraints that were unsatisfied leading
    to the failure."""

    optimized_waypoints: list[WaypointOptimizationOptimizedWaypoint] = Field(alias="OptimizedWaypoints")
    """Waypoints in the order of the optimized sequence."""

    pricing_bucket: str = Field(alias="PricingBucket")
    """The pricing bucket for which the query is charged at."""

    time_breakdown: WaypointOptimizationTimeBreakdown = Field(alias="TimeBreakdown")


class OptimizeWaypointsResponseDict(TypedDict):
    connections: list[WaypointOptimizationConnectionDict]
    distance: int
    duration: int
    impeding_waypoints: list[WaypointOptimizationImpedingWaypointDict]
    optimized_waypoints: list[WaypointOptimizationOptimizedWaypointDict]
    pricing_bucket: str
    time_breakdown: WaypointOptimizationTimeBreakdownDict
