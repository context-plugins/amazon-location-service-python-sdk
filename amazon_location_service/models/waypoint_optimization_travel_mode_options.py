from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .waypoint_optimization_pedestrian_options import (
    WaypointOptimizationPedestrianOptions,
    WaypointOptimizationPedestrianOptionsDict,
)
from .waypoint_optimization_truck_options import WaypointOptimizationTruckOptions, WaypointOptimizationTruckOptionsDict


class WaypointOptimizationTravelModeOptions(SdkBaseModel):
    pedestrian: Optional[WaypointOptimizationPedestrianOptions] = Field(default=UNSET, alias="Pedestrian")
    truck: Optional[WaypointOptimizationTruckOptions] = Field(default=UNSET, alias="Truck")


class WaypointOptimizationTravelModeOptionsDict(TypedDict):
    pedestrian: NotRequired[WaypointOptimizationPedestrianOptionsDict]
    truck: NotRequired[WaypointOptimizationTruckOptionsDict]
