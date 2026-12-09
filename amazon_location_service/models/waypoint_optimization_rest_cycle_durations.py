from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WaypointOptimizationRestCycleDurations(SdkBaseModel):
    rest_duration: int = Field(alias="RestDuration")
    """Resting phase of the cycle. Unit: seconds"""

    work_duration: int = Field(alias="WorkDuration")
    """Working phase of the cycle. Unit: seconds"""


class WaypointOptimizationRestCycleDurationsDict(TypedDict):
    rest_duration: int
    work_duration: int
