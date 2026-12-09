from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.optimize_routing_for_v2_route_matrix_request import OptimizeRoutingForV2RouteMatrixRequestOrStr
from .enums.travel_mode_v2_route_matrix_request import TravelModeV2RouteMatrixRequestOrStr
from .route_matrix_allow_options import RouteMatrixAllowOptions, RouteMatrixAllowOptionsDict
from .route_matrix_avoidance_options import RouteMatrixAvoidanceOptions, RouteMatrixAvoidanceOptionsDict
from .route_matrix_boundary import RouteMatrixBoundary, RouteMatrixBoundaryDict
from .route_matrix_destination import RouteMatrixDestination, RouteMatrixDestinationDict
from .route_matrix_exclusion_options import RouteMatrixExclusionOptions, RouteMatrixExclusionOptionsDict
from .route_matrix_origin import RouteMatrixOrigin, RouteMatrixOriginDict
from .route_matrix_traffic_options import RouteMatrixTrafficOptions, RouteMatrixTrafficOptionsDict
from .route_matrix_travel_mode_options import RouteMatrixTravelModeOptions, RouteMatrixTravelModeOptionsDict


class V2RouteMatrixRequest(SdkBaseModel):
    allow: Optional[RouteMatrixAllowOptions] = Field(default=UNSET, alias="Allow")
    avoid: Optional[RouteMatrixAvoidanceOptions] = Field(default=UNSET, alias="Avoid")
    depart_now: Optional[bool] = Field(default=UNSET, alias="DepartNow")
    """Uses the current time as the time of departure."""

    departure_time: Optional[str] = Field(default=UNSET, alias="DepartureTime")
    """Time of departure from the origin. Time format:YYYY-MM-DDThh:mm:ss.sssZ | YYYY-MM-DDThh:mm:ss.sss+hh:mm Examples:
    2020-04-22T17:57:24Z 2020-04-22T17:57:24+02:00"""

    destinations: list[RouteMatrixDestination] = Field(alias="Destinations")
    """List of destinations for the route in World Geodetic System (WGS 84) format: [longitude, latitude]. Route
    calculations are billed for each origin and destination pair. If you use a large matrix of origins and destinations,
    your costs will increase accordingly. For more information, see Routes pricing in the Amazon Location Service
    Developer Guide. The maximum number of destinations depends on the routing boundary configuration: With
    RoutingBoundary.Geometry set: maximum 500 destinations With RoutingBoundary.Unbounded set to true: maximum 100
    destinations For GrabMaps customers in ap-southeast-"""

    exclude: Optional[RouteMatrixExclusionOptions] = Field(default=UNSET, alias="Exclude")
    optimize_routing_for: Optional[OptimizeRoutingForV2RouteMatrixRequestOrStr] = Field(
        default=UNSET, alias="OptimizeRoutingFor"
    )
    """Controls the trade-off between finding the shortest travel time (FastestRoute) and the shortest distance
    (ShortestRoute) when calculating reachable areas. Default value: FastestRoute"""

    origins: list[RouteMatrixOrigin] = Field(alias="Origins")
    """List of origins for the route in World Geodetic System (WGS 84) format: [longitude, latitude]. Route calculations
    are billed for each origin and destination pair. Using a large amount of Origins in a request can lead you to incur
    unexpected charges. For more information, see Routes pricing in the Amazon Location Service Developer Guide. The
    maximum number of origins depends on the routing boundary configuration: With RoutingBoundary.Geometry set: maximum
    500 origins With RoutingBoundary.Unbounded set to true: maximum 15 origins For GrabMaps customers in ap-southeast-1
    and ap-southeast-5: maxim"""

    routing_boundary: Optional[RouteMatrixBoundary] = Field(default=UNSET, alias="RoutingBoundary")
    traffic: Optional[RouteMatrixTrafficOptions] = Field(default=UNSET, alias="Traffic")
    travel_mode: Optional[TravelModeV2RouteMatrixRequestOrStr] = Field(default=UNSET, alias="TravelMode")
    """Specifies the mode of transport when calculating a route. Used in estimating the speed of travel and road
    compatibility. For GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions support only Car, Pedestrian, and
    Scooter. Default value: Car"""

    travel_mode_options: Optional[RouteMatrixTravelModeOptions] = Field(default=UNSET, alias="TravelModeOptions")


class V2RouteMatrixRequestDict(TypedDict):
    allow: NotRequired[RouteMatrixAllowOptionsDict]
    avoid: NotRequired[RouteMatrixAvoidanceOptionsDict]
    depart_now: NotRequired[bool]
    departure_time: NotRequired[str]
    destinations: list[RouteMatrixDestinationDict]
    exclude: NotRequired[RouteMatrixExclusionOptionsDict]
    optimize_routing_for: NotRequired[OptimizeRoutingForV2RouteMatrixRequestOrStr]
    origins: list[RouteMatrixOriginDict]
    routing_boundary: NotRequired[RouteMatrixBoundaryDict]
    traffic: NotRequired[RouteMatrixTrafficOptionsDict]
    travel_mode: NotRequired[TravelModeV2RouteMatrixRequestOrStr]
    travel_mode_options: NotRequired[RouteMatrixTravelModeOptionsDict]
