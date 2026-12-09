from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRouteVehicleIncident(str, Enum):
    """Type of the incident."""

    ACCIDENT = "Accident"
    CONGESTION = "Congestion"
    CONSTRUCTION = "Construction"
    DISABLED_VEHICLE = "DisabledVehicle"
    LANE_RESTRICTION = "LaneRestriction"
    MASS_TRANSIT = "MassTransit"
    OTHER = "Other"
    PLANNED_EVENT = "PlannedEvent"
    ROAD_CLOSURE = "RoadClosure"
    ROAD_HAZARD = "RoadHazard"
    WEATHER = "Weather"

    __str__ = str.__str__


TypeRouteVehicleIncidentOrStr: TypeAlias = Annotated[
    TypeRouteVehicleIncident | str, open_enum_validator(TypeRouteVehicleIncident)
]
