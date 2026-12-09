from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeRouteFerryNotice(str, Enum):
    """Code corresponding to the issue."""

    ACCURATE_POLYLINE_UNAVAILABLE = "AccuratePolylineUnavailable"
    NO_SCHEDULE = "NoSchedule"
    OTHER = "Other"
    VIOLATED_AVOID_FERRY = "ViolatedAvoidFerry"
    VIOLATED_AVOID_RAIL_FERRY = "ViolatedAvoidRailFerry"
    SEASONAL_CLOSURE = "SeasonalClosure"
    POTENTIAL_VIOLATED_VEHICLE_RESTRICTION_USAGE = "PotentialViolatedVehicleRestrictionUsage"
    VIOLATED_AVOID_AREAS = "ViolatedAvoidAreas"
    VIOLATED_VEHICLE_RESTRICTION = "ViolatedVehicleRestriction"

    __str__ = str.__str__


CodeRouteFerryNoticeOrStr: TypeAlias = Annotated[CodeRouteFerryNotice | str, open_enum_validator(CodeRouteFerryNotice)]
