from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .waypoint_optimization_access_hours_entry import (
    WaypointOptimizationAccessHoursEntry,
    WaypointOptimizationAccessHoursEntryDict,
)


class WaypointOptimizationAccessHours(SdkBaseModel):
    from_: WaypointOptimizationAccessHoursEntry = Field(alias="From")
    to: WaypointOptimizationAccessHoursEntry = Field(alias="To")


class WaypointOptimizationAccessHoursDict(TypedDict):
    from_: WaypointOptimizationAccessHoursEntryDict
    to: WaypointOptimizationAccessHoursEntryDict
