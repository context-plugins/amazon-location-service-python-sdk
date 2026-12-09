from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeRouteVehicleNotice(str, Enum):
    """Code corresponding to the issue."""

    ACCURATE_POLYLINE_UNAVAILABLE = "AccuratePolylineUnavailable"
    OTHER = "Other"
    POTENTIAL_VIOLATED_AVOID_TOLL_ROAD_USAGE = "PotentialViolatedAvoidTollRoadUsage"
    POTENTIAL_VIOLATED_CARPOOL_USAGE = "PotentialViolatedCarpoolUsage"
    POTENTIAL_VIOLATED_TURN_RESTRICTION_USAGE = "PotentialViolatedTurnRestrictionUsage"
    POTENTIAL_VIOLATED_VEHICLE_RESTRICTION_USAGE = "PotentialViolatedVehicleRestrictionUsage"
    POTENTIAL_VIOLATED_ZONE_RESTRICTION_USAGE = "PotentialViolatedZoneRestrictionUsage"
    SEASONAL_CLOSURE = "SeasonalClosure"
    TOLLS_DATA_TEMPORARILY_UNAVAILABLE = "TollsDataTemporarilyUnavailable"
    TOLLS_DATA_UNAVAILABLE = "TollsDataUnavailable"
    TOLL_TRANSPONDER = "TollTransponder"
    VIOLATED_AVOID_CONTROLLED_ACCESS_HIGHWAY = "ViolatedAvoidControlledAccessHighway"
    VIOLATED_AVOID_DIFFICULT_TURNS = "ViolatedAvoidDifficultTurns"
    VIOLATED_AVOID_DIRT_ROAD = "ViolatedAvoidDirtRoad"
    VIOLATED_AVOID_SEASONAL_CLOSURE = "ViolatedAvoidSeasonalClosure"
    VIOLATED_AVOID_TOLL_ROAD = "ViolatedAvoidTollRoad"
    VIOLATED_AVOID_TOLL_TRANSPONDER = "ViolatedAvoidTollTransponder"
    VIOLATED_AVOID_TRUCK_ROAD_TYPE = "ViolatedAvoidTruckRoadType"
    VIOLATED_AVOID_TUNNEL = "ViolatedAvoidTunnel"
    VIOLATED_AVOID_U_TURNS = "ViolatedAvoidUTurns"
    VIOLATED_BLOCKED_ROAD = "ViolatedBlockedRoad"
    VIOLATED_CARPOOL = "ViolatedCarpool"
    VIOLATED_EMERGENCY_GATE = "ViolatedEmergencyGate"
    VIOLATED_START_DIRECTION = "ViolatedStartDirection"
    VIOLATED_TURN_RESTRICTION = "ViolatedTurnRestriction"
    VIOLATED_VEHICLE_RESTRICTION = "ViolatedVehicleRestriction"
    VIOLATED_ZONE_RESTRICTION = "ViolatedZoneRestriction"
    TRAVEL_TIME_EXCEEDS_DRIVER_WORK_HOURS = "TravelTimeExceedsDriverWorkHours"

    __str__ = str.__str__


CodeRouteVehicleNoticeOrStr: TypeAlias = Annotated[
    CodeRouteVehicleNotice | str, open_enum_validator(CodeRouteVehicleNotice)
]
