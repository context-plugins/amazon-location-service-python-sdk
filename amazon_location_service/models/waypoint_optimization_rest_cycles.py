from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .waypoint_optimization_rest_cycle_durations import (
    WaypointOptimizationRestCycleDurations,
    WaypointOptimizationRestCycleDurationsDict,
)


class WaypointOptimizationRestCycles(SdkBaseModel):
    long_cycle: WaypointOptimizationRestCycleDurations = Field(alias="LongCycle")
    short_cycle: WaypointOptimizationRestCycleDurations = Field(alias="ShortCycle")


class WaypointOptimizationRestCyclesDict(TypedDict):
    long_cycle: WaypointOptimizationRestCycleDurationsDict
    short_cycle: WaypointOptimizationRestCycleDurationsDict
