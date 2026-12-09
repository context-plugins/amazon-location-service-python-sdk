from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.algorithm import AlgorithmOrStr
from .waypoint_optimization_driving_distance_options import (
    WaypointOptimizationDrivingDistanceOptions,
    WaypointOptimizationDrivingDistanceOptionsDict,
)


class WaypointOptimizationClusteringOptions(SdkBaseModel):
    algorithm: AlgorithmOrStr = Field(alias="Algorithm")
    """The algorithm to be used. DrivingDistance assigns all the waypoints that are within driving distance of each
    other into a single cluster. TopologySegment assigns all the waypoints that are within the same topology segment
    into a single cluster. A Topology segment is a linear stretch of road between two junctions."""

    driving_distance_options: Optional[WaypointOptimizationDrivingDistanceOptions] = Field(
        default=UNSET, alias="DrivingDistanceOptions"
    )


class WaypointOptimizationClusteringOptionsDict(TypedDict):
    algorithm: AlgorithmOrStr
    driving_distance_options: NotRequired[WaypointOptimizationDrivingDistanceOptionsDict]
