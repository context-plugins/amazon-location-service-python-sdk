from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.optimize_sequencing_for import OptimizeSequencingForOrStr
from .enums.travel_mode_car_pedestrian import TravelModeCarPedestrianOrStr
from .waypoint_optimization_avoidance_options import (
    WaypointOptimizationAvoidanceOptions,
    WaypointOptimizationAvoidanceOptionsDict,
)
from .waypoint_optimization_clustering_options import (
    WaypointOptimizationClusteringOptions,
    WaypointOptimizationClusteringOptionsDict,
)
from .waypoint_optimization_destination_options import (
    WaypointOptimizationDestinationOptions,
    WaypointOptimizationDestinationOptionsDict,
)
from .waypoint_optimization_driver_options import (
    WaypointOptimizationDriverOptions,
    WaypointOptimizationDriverOptionsDict,
)
from .waypoint_optimization_exclusion_options import (
    WaypointOptimizationExclusionOptions,
    WaypointOptimizationExclusionOptionsDict,
)
from .waypoint_optimization_origin_options import (
    WaypointOptimizationOriginOptions,
    WaypointOptimizationOriginOptionsDict,
)
from .waypoint_optimization_traffic_options import (
    WaypointOptimizationTrafficOptions,
    WaypointOptimizationTrafficOptionsDict,
)
from .waypoint_optimization_travel_mode_options import (
    WaypointOptimizationTravelModeOptions,
    WaypointOptimizationTravelModeOptionsDict,
)
from .waypoint_optimization_waypoint import WaypointOptimizationWaypoint, WaypointOptimizationWaypointDict


class V2OptimizeWaypointsRequest(SdkBaseModel):
    avoid: Optional[WaypointOptimizationAvoidanceOptions] = Field(default=UNSET, alias="Avoid")
    clustering: Optional[WaypointOptimizationClusteringOptions] = Field(default=UNSET, alias="Clustering")
    departure_time: Optional[str] = Field(default=UNSET, alias="DepartureTime")
    """Departure time from the waypoint. Time format:YYYY-MM-DDThh:mm:ss.sssZ | YYYY-MM-DDThh:mm:ss.sss+hh:mm Examples:
    2020-04-22T17:57:24Z 2020-04-22T17:57:24+02:00"""

    destination: Optional[list[float]] = Field(default=UNSET, alias="Destination")
    """The final position for the route in the World Geodetic System (WGS 84) format: [longitude, latitude]."""

    destination_options: Optional[WaypointOptimizationDestinationOptions] = Field(
        default=UNSET, alias="DestinationOptions"
    )
    driver: Optional[WaypointOptimizationDriverOptions] = Field(default=UNSET, alias="Driver")
    exclude: Optional[WaypointOptimizationExclusionOptions] = Field(default=UNSET, alias="Exclude")
    optimize_sequencing_for: Optional[OptimizeSequencingForOrStr] = Field(default=UNSET, alias="OptimizeSequencingFor")
    """Specifies the optimization criteria for the calculated sequence. Default value: FastestRoute."""

    origin: list[float] = Field(alias="Origin")
    """The start position for the route in World Geodetic System (WGS 84) format: [longitude, latitude]."""

    origin_options: Optional[WaypointOptimizationOriginOptions] = Field(default=UNSET, alias="OriginOptions")
    traffic: Optional[WaypointOptimizationTrafficOptions] = Field(default=UNSET, alias="Traffic")
    travel_mode: Optional[TravelModeCarPedestrianOrStr] = Field(default=UNSET, alias="TravelMode")
    """Specifies the mode of transport when calculating a route. Used in estimating the speed of travel and road
    compatibility. Default value: Car"""

    travel_mode_options: Optional[WaypointOptimizationTravelModeOptions] = Field(
        default=UNSET, alias="TravelModeOptions"
    )
    waypoints: Optional[list[WaypointOptimizationWaypoint]] = Field(default=UNSET, alias="Waypoints")
    """List of waypoints between the Origin and Destination, in World Geodetic System (WGS 84) format: [longitude,
    latitude]. The maximum number of waypoints allowed per request: Maximum 50 waypoints per request Maximum 20
    waypoints when using constraints (AccessHours, AppointmentTime, ServiceDuration, Heading, SideOfStreet, Before)"""


class V2OptimizeWaypointsRequestDict(TypedDict):
    avoid: NotRequired[WaypointOptimizationAvoidanceOptionsDict]
    clustering: NotRequired[WaypointOptimizationClusteringOptionsDict]
    departure_time: NotRequired[str]
    destination: NotRequired[list[float]]
    destination_options: NotRequired[WaypointOptimizationDestinationOptionsDict]
    driver: NotRequired[WaypointOptimizationDriverOptionsDict]
    exclude: NotRequired[WaypointOptimizationExclusionOptionsDict]
    optimize_sequencing_for: NotRequired[OptimizeSequencingForOrStr]
    origin: list[float]
    origin_options: NotRequired[WaypointOptimizationOriginOptionsDict]
    traffic: NotRequired[WaypointOptimizationTrafficOptionsDict]
    travel_mode: NotRequired[TravelModeCarPedestrianOrStr]
    travel_mode_options: NotRequired[WaypointOptimizationTravelModeOptionsDict]
    waypoints: NotRequired[list[WaypointOptimizationWaypointDict]]
