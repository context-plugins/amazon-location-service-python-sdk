from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WaypointOptimizationTimeBreakdown(SdkBaseModel):
    rest_duration: int = Field(alias="RestDuration")
    """Resting phase of the cycle. Unit: seconds"""

    service_duration: int = Field(alias="ServiceDuration")
    """Service time spent at the destination. At an appointment, the service time should be the appointment duration.
    Unit: seconds"""

    travel_duration: int = Field(alias="TravelDuration")
    """Traveling phase of the cycle. Unit: seconds"""

    wait_duration: int = Field(alias="WaitDuration")
    """Waiting phase of the cycle. Unit: seconds"""


class WaypointOptimizationTimeBreakdownDict(TypedDict):
    rest_duration: int
    service_duration: int
    travel_duration: int
    wait_duration: int
