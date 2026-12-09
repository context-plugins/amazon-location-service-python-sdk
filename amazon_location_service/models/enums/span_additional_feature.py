from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SpanAdditionalFeature(str, Enum):
    BEST_CASE_DURATION = "BestCaseDuration"
    CAR_ACCESS = "CarAccess"
    COUNTRY = "Country"
    DISTANCE = "Distance"
    DURATION = "Duration"
    DYNAMIC_SPEED = "DynamicSpeed"
    FUNCTIONAL_CLASSIFICATION = "FunctionalClassification"
    GATES = "Gates"
    INCIDENTS = "Incidents"
    NAMES = "Names"
    NOTICES = "Notices"
    PEDESTRIAN_ACCESS = "PedestrianAccess"
    RAILWAY_CROSSINGS = "RailwayCrossings"
    REGION = "Region"
    ROAD_ATTRIBUTES = "RoadAttributes"
    ROUTE_NUMBERS = "RouteNumbers"
    SCOOTER_ACCESS = "ScooterAccess"
    SPEED_LIMIT = "SpeedLimit"
    TOLL_SYSTEMS = "TollSystems"
    TRUCK_ACCESS = "TruckAccess"
    TRUCK_ROAD_TYPES = "TruckRoadTypes"
    TYPICAL_DURATION = "TypicalDuration"
    ZONES = "Zones"
    CONSUMPTION = "Consumption"

    __str__ = str.__str__


SpanAdditionalFeatureOrStr: TypeAlias = Annotated[
    SpanAdditionalFeature | str, open_enum_validator(SpanAdditionalFeature)
]
