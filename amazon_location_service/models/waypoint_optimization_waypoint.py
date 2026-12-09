from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .waypoint_optimization_access_hours import WaypointOptimizationAccessHours, WaypointOptimizationAccessHoursDict
from .waypoint_optimization_side_of_street_options import (
    WaypointOptimizationSideOfStreetOptions,
    WaypointOptimizationSideOfStreetOptionsDict,
)


class WaypointOptimizationWaypoint(SdkBaseModel):
    access_hours: Optional[WaypointOptimizationAccessHours] = Field(default=UNSET, alias="AccessHours")
    appointment_time: Optional[str] = Field(default=UNSET, alias="AppointmentTime")
    """Appointment time at the waypoint."""

    before: Optional[list[int]] = Field(default=UNSET, alias="Before")
    """Constraint defining what waypoints are to be visited after this waypoint."""

    heading: Optional[float] = Field(default=UNSET, alias="Heading")
    """GPS Heading at the position."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The waypoint Id."""

    position: list[float] = Field(alias="Position")
    """Position in World Geodetic System (WGS 84) format: [longitude, latitude]."""

    service_duration: Optional[int] = Field(default=UNSET, alias="ServiceDuration")
    """Service time spent at the waypoint. At an appointment, the service time should be the appointment duration. Unit:
    seconds"""

    side_of_street: Optional[WaypointOptimizationSideOfStreetOptions] = Field(default=UNSET, alias="SideOfStreet")


class WaypointOptimizationWaypointDict(TypedDict):
    access_hours: NotRequired[WaypointOptimizationAccessHoursDict]
    appointment_time: NotRequired[str]
    before: NotRequired[list[int]]
    heading: NotRequired[float]
    id: NotRequired[str]
    position: list[float]
    service_duration: NotRequired[int]
    side_of_street: NotRequired[WaypointOptimizationSideOfStreetOptionsDict]
