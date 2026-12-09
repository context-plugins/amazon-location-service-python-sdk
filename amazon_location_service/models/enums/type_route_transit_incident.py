from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRouteTransitIncident(str, Enum):
    """Type of the incident."""

    ACCIDENT = "Accident"
    CONSTRUCTION = "Construction"
    DEMONSTRATION = "Demonstration"
    HOLIDAY = "Holiday"
    MAINTENANCE = "Maintenance"
    MEDICAL_EMERGENCY = "MedicalEmergency"
    OTHER = "Other"
    POLICE_ACTIVITY = "PoliceActivity"
    STRIKE = "Strike"
    TECHNICAL_PROBLEM = "TechnicalProblem"
    WEATHER = "Weather"

    __str__ = str.__str__


TypeRouteTransitIncidentOrStr: TypeAlias = Annotated[
    TypeRouteTransitIncident | str, open_enum_validator(TypeRouteTransitIncident)
]
