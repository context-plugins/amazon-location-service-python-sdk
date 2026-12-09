from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.severity import SeverityOrStr
from .enums.type_route_vehicle_incident import TypeRouteVehicleIncidentOrStr


class RouteVehicleIncident(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Brief readable description of the incident."""

    end_time: Optional[str] = Field(default=UNSET, alias="EndTime")
    """End timestamp of the incident."""

    severity: Optional[SeverityOrStr] = Field(default=UNSET, alias="Severity")
    """Severity of the incident Critical - The part of the route the incident affects is unusable. Major- Major impact
    on the leg duration, for example stop and go Minor- Minor impact on the leg duration, for example traffic jam Low -
    Low on duration, for example slightly increased traffic"""

    start_time: Optional[str] = Field(default=UNSET, alias="StartTime")
    """Start time of the incident."""

    type_: Optional[TypeRouteVehicleIncidentOrStr] = Field(default=UNSET, alias="Type")
    """Type of the incident."""


class RouteVehicleIncidentDict(TypedDict):
    description: NotRequired[str]
    end_time: NotRequired[str]
    severity: NotRequired[SeverityOrStr]
    start_time: NotRequired[str]
    type_: NotRequired[TypeRouteVehicleIncidentOrStr]
