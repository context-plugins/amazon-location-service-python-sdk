from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeRouteTransitNotice(str, Enum):
    """Code corresponding to the issue."""

    ACCURATE_POLYLINE_UNAVAILABLE = "AccuratePolylineUnavailable"
    INTERMEDIATE_STOPS_UNAVAILABLE = "IntermediateStopsUnavailable"
    NO_SCHEDULE = "NoSchedule"
    OTHER = "Other"
    POTENTIAL_VIOLATED_VEHICLE_RESTRICTION_USAGE = "PotentialViolatedVehicleRestrictionUsage"
    SCHEDULED_TIMES = "ScheduledTimes"
    SEASONAL_CLOSURE = "SeasonalClosure"
    VIOLATED_AVOID_FERRY = "ViolatedAvoidFerry"
    VIOLATED_AVOID_RAIL_FERRY = "ViolatedAvoidRailFerry"
    VIOLATED_EXCLUDED_TRANSIT_MODE = "ViolatedExcludedTransitMode"
    VIOLATED_VEHICLE_RESTRICTION = "ViolatedVehicleRestriction"
    VIOLATED_AVOID_AREAS = "ViolatedAvoidAreas"

    __str__ = str.__str__


CodeRouteTransitNoticeOrStr: TypeAlias = Annotated[
    CodeRouteTransitNotice | str, open_enum_validator(CodeRouteTransitNotice)
]
