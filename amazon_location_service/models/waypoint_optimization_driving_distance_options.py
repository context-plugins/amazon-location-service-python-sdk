from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WaypointOptimizationDrivingDistanceOptions(SdkBaseModel):
    driving_distance: int = Field(alias="DrivingDistance")
    """DrivingDistance assigns all the waypoints that are within driving distance of each other into a single
    cluster."""


class WaypointOptimizationDrivingDistanceOptionsDict(TypedDict):
    driving_distance: int
