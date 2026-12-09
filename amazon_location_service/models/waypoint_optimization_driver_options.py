from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.treat_service_time_as import TreatServiceTimeAsOrStr
from .waypoint_optimization_rest_cycles import WaypointOptimizationRestCycles, WaypointOptimizationRestCyclesDict
from .waypoint_optimization_rest_profile import WaypointOptimizationRestProfile, WaypointOptimizationRestProfileDict


class WaypointOptimizationDriverOptions(SdkBaseModel):
    rest_cycles: Optional[WaypointOptimizationRestCycles] = Field(default=UNSET, alias="RestCycles")
    rest_profile: Optional[WaypointOptimizationRestProfile] = Field(default=UNSET, alias="RestProfile")
    treat_service_time_as: Optional[TreatServiceTimeAsOrStr] = Field(default=UNSET, alias="TreatServiceTimeAs")
    """If the service time provided at a waypoint/destination should be considered as rest or work. This contributes to
    the total time breakdown returned within the response."""


class WaypointOptimizationDriverOptionsDict(TypedDict):
    rest_cycles: NotRequired[WaypointOptimizationRestCyclesDict]
    rest_profile: NotRequired[WaypointOptimizationRestProfileDict]
    treat_service_time_as: NotRequired[TreatServiceTimeAsOrStr]
