from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instructions_measurement_system import InstructionsMeasurementSystemOrStr
from .enums.leg_additional_feature import LegAdditionalFeatureOrStr
from .enums.leg_geometry_format_v2_routes_request import LegGeometryFormatV2RoutesRequestOrStr
from .enums.optimize_routing_for_amazon_location_service_routes_api import (
    OptimizeRoutingForAmazonLocationServiceRoutesApiOrStr,
)
from .enums.span_additional_feature import SpanAdditionalFeatureOrStr
from .enums.travel_mode_v2_routes_request import TravelModeV2RoutesRequestOrStr
from .enums.travel_step_type import TravelStepTypeOrStr
from .route_allow_options import RouteAllowOptions, RouteAllowOptionsDict
from .route_avoidance_options import RouteAvoidanceOptions, RouteAvoidanceOptionsDict
from .route_destination_options import RouteDestinationOptions, RouteDestinationOptionsDict
from .route_driver_options import RouteDriverOptions, RouteDriverOptionsDict
from .route_exclusion_options import RouteExclusionOptions, RouteExclusionOptionsDict
from .route_origin_options import RouteOriginOptions, RouteOriginOptionsDict
from .route_toll_options import RouteTollOptions, RouteTollOptionsDict
from .route_traffic_options import RouteTrafficOptions, RouteTrafficOptionsDict
from .route_travel_mode_options import RouteTravelModeOptions, RouteTravelModeOptionsDict
from .route_waypoint import RouteWaypoint, RouteWaypointDict


class V2RoutesRequest(SdkBaseModel):
    allow: Optional[RouteAllowOptions] = Field(default=UNSET, alias="Allow")
    arrival_time: Optional[str] = Field(default=UNSET, alias="ArrivalTime")
    """Time of arrival at the destination. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps
    customers. Time format:YYYY-MM-DDThh:mm:ss.sssZ | YYYY-MM-DDThh:mm:ss.sss+hh:mm Examples: 2020-04-22T17:57:24Z
    2020-04-22T17:57:24+02:00"""

    avoid: Optional[RouteAvoidanceOptions] = Field(default=UNSET, alias="Avoid")
    depart_now: Optional[bool] = Field(default=UNSET, alias="DepartNow")
    """Uses the current time as the time of departure."""

    departure_time: Optional[str] = Field(default=UNSET, alias="DepartureTime")
    """Time of departure from the origin. Time format:YYYY-MM-DDThh:mm:ss.sssZ | YYYY-MM-DDThh:mm:ss.sss+hh:mm Examples:
    2020-04-22T17:57:24Z 2020-04-22T17:57:24+02:00"""

    destination: list[float] = Field(alias="Destination")
    """The final position for the route. In the World Geodetic System (WGS 84) format: [longitude, latitude]."""

    destination_options: Optional[RouteDestinationOptions] = Field(default=UNSET, alias="DestinationOptions")
    driver: Optional[RouteDriverOptions] = Field(default=UNSET, alias="Driver")
    exclude: Optional[RouteExclusionOptions] = Field(default=UNSET, alias="Exclude")
    instructions_measurement_system: Optional[InstructionsMeasurementSystemOrStr] = Field(
        default=UNSET, alias="InstructionsMeasurementSystem"
    )
    """Measurement system to be used for instructions within steps in the response."""

    languages: Optional[list[str]] = Field(default=UNSET, alias="Languages")
    """List of languages for instructions within steps in the response. Not supported in ap-southeast-1 and
    ap-southeast-5 regions for GrabMaps customers. Instructions in the requested language are returned only if they are
    available."""

    leg_additional_features: Optional[list[LegAdditionalFeatureOrStr]] = Field(
        default=UNSET, alias="LegAdditionalFeatures"
    )
    """A list of optional additional parameters such as timezone that can be requested for each result. For GrabMaps
    customers, ap-southeast-1 and ap-southeast-5 regions support only PassThroughWaypoints, Summary, and
    TravelStepInstructions Elevation: Retrieves the elevation information for each location. Incidents: Provides
    information on traffic incidents along the route. PassThroughWaypoints: Indicates waypoints that are passed through
    without stopping. Summary: Returns a summary of the route, including distance and duration. Tolls: Supplies toll
    cost information along the route. TravelStepInstruc"""

    leg_geometry_format: Optional[LegGeometryFormatV2RoutesRequestOrStr] = Field(
        default=UNSET, alias="LegGeometryFormat"
    )
    """Specifies the format of the geometry returned for each leg of the route. You can choose between two different
    geometry encoding formats. FlexiblePolyline: A compact and precise encoding format for the leg geometry. For more
    information on the format, see the GitHub repository for https://github.com/aws-geospatial/polyline. Simple: A less
    compact encoding, which is easier to decode but may be less precise and result in larger payloads."""

    max_alternatives: Optional[int] = Field(default=UNSET, alias="MaxAlternatives")
    """Maximum number of alternative routes to be provided in the response, if available. For GrabMaps customers,
    ap-southeast-1 and ap-southeast-5 regions support only up to 3 alternative routes."""

    optimize_routing_for: Optional[OptimizeRoutingForAmazonLocationServiceRoutesApiOrStr] = Field(
        default=UNSET, alias="OptimizeRoutingFor"
    )
    """Controls the trade-off between achieving the shortest travel time (FastestRoute) and achieving the shortest
    physical distance ((ShortestRoute) when calculating each route in the matrix. Default value: FastestRoute"""

    origin: list[float] = Field(alias="Origin")
    """The start position for the route in World Geodetic System (WGS 84) format: [longitude, latitude]."""

    origin_options: Optional[RouteOriginOptions] = Field(default=UNSET, alias="OriginOptions")
    span_additional_features: Optional[list[SpanAdditionalFeatureOrStr]] = Field(
        default=UNSET, alias="SpanAdditionalFeatures"
    )
    """A list of optional features such as SpeedLimit that can be requested for a Span. A span is a section of a Leg for
    which the requested features have the same values. Not supported in ap-southeast-1 and ap-southeast-5 regions for
    GrabMaps customers."""

    tolls: Optional[RouteTollOptions] = Field(default=UNSET, alias="Tolls")
    traffic: Optional[RouteTrafficOptions] = Field(default=UNSET, alias="Traffic")
    travel_mode: Optional[TravelModeV2RoutesRequestOrStr] = Field(default=UNSET, alias="TravelMode")
    """Specifies the mode of transport when calculating a route. Used in estimating the speed of travel and road
    compatibility. For GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions support only Car, Pedestrian, and
    Scooter values. Default value: Car"""

    travel_mode_options: Optional[RouteTravelModeOptions] = Field(default=UNSET, alias="TravelModeOptions")
    travel_step_type: Optional[TravelStepTypeOrStr] = Field(default=UNSET, alias="TravelStepType")
    """Type of step returned by the response. Default provides basic steps intended for web based applications.
    TurnByTurn provides detailed instructions with more granularity intended for a turn based navigation system. For
    GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions Default does not return any steps."""

    waypoints: Optional[list[RouteWaypoint]] = Field(default=UNSET, alias="Waypoints")
    """List of waypoints between the Origin and Destination. For GrabMaps customers, ap-southeast-1 and ap-southeast-5
    regions max length is 100. Max length: 23"""


class V2RoutesRequestDict(TypedDict):
    allow: NotRequired[RouteAllowOptionsDict]
    arrival_time: NotRequired[str]
    avoid: NotRequired[RouteAvoidanceOptionsDict]
    depart_now: NotRequired[bool]
    departure_time: NotRequired[str]
    destination: list[float]
    destination_options: NotRequired[RouteDestinationOptionsDict]
    driver: NotRequired[RouteDriverOptionsDict]
    exclude: NotRequired[RouteExclusionOptionsDict]
    instructions_measurement_system: NotRequired[InstructionsMeasurementSystemOrStr]
    languages: NotRequired[list[str]]
    leg_additional_features: NotRequired[list[LegAdditionalFeatureOrStr]]
    leg_geometry_format: NotRequired[LegGeometryFormatV2RoutesRequestOrStr]
    max_alternatives: NotRequired[int]
    optimize_routing_for: NotRequired[OptimizeRoutingForAmazonLocationServiceRoutesApiOrStr]
    origin: list[float]
    origin_options: NotRequired[RouteOriginOptionsDict]
    span_additional_features: NotRequired[list[SpanAdditionalFeatureOrStr]]
    tolls: NotRequired[RouteTollOptionsDict]
    traffic: NotRequired[RouteTrafficOptionsDict]
    travel_mode: NotRequired[TravelModeV2RoutesRequestOrStr]
    travel_mode_options: NotRequired[RouteTravelModeOptionsDict]
    travel_step_type: NotRequired[TravelStepTypeOrStr]
    waypoints: NotRequired[list[RouteWaypointDict]]
