from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .waypoint_optimization_access_hours import WaypointOptimizationAccessHours, WaypointOptimizationAccessHoursDict
from .waypoint_optimization_side_of_street_options import (
    WaypointOptimizationSideOfStreetOptions,
    WaypointOptimizationSideOfStreetOptionsDict,
)


class WaypointOptimizationDestinationOptions(SdkBaseModel):
    access_hours: Optional[WaypointOptimizationAccessHours] = Field(default=UNSET, alias="AccessHours")
    appointment_time: Optional[str] = Field(default=UNSET, alias="AppointmentTime")
    """Appointment time at the destination."""

    heading: Optional[float] = Field(default=UNSET, alias="Heading")
    """GPS Heading at the position."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The waypoint Id."""

    service_duration: Optional[int] = Field(default=UNSET, alias="ServiceDuration")
    """Service time spent at the destination. At an appointment, the service time should be the appointment duration.
    Unit: seconds"""

    side_of_street: Optional[WaypointOptimizationSideOfStreetOptions] = Field(default=UNSET, alias="SideOfStreet")


class WaypointOptimizationDestinationOptionsDict(TypedDict):
    access_hours: NotRequired[WaypointOptimizationAccessHoursDict]
    appointment_time: NotRequired[str]
    heading: NotRequired[float]
    id: NotRequired[str]
    service_duration: NotRequired[int]
    side_of_street: NotRequired[WaypointOptimizationSideOfStreetOptionsDict]
