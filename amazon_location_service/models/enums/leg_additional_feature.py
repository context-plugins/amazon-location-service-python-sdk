from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LegAdditionalFeature(str, Enum):
    ELEVATION = "Elevation"
    INCIDENTS = "Incidents"
    PASS_THROUGH_WAYPOINTS = "PassThroughWaypoints"
    SUMMARY = "Summary"
    TOLLS = "Tolls"
    TRAVEL_STEP_INSTRUCTIONS = "TravelStepInstructions"
    TRUCK_ROAD_TYPES = "TruckRoadTypes"
    TYPICAL_DURATION = "TypicalDuration"
    ZONES = "Zones"
    BOOKINGS = "Bookings"
    INTERMEDIATE_STOPS = "IntermediateStops"
    NEXT_DEPARTURES = "NextDepartures"

    __str__ = str.__str__


LegAdditionalFeatureOrStr: TypeAlias = Annotated[LegAdditionalFeature | str, open_enum_validator(LegAdditionalFeature)]
