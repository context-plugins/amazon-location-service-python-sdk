from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_pass_through_waypoint import RoutePassThroughWaypoint, RoutePassThroughWaypointDict
from .route_pedestrian_after_travel_step import RoutePedestrianAfterTravelStep, RoutePedestrianAfterTravelStepDict
from .route_pedestrian_arrival import RoutePedestrianArrival, RoutePedestrianArrivalDict
from .route_pedestrian_departure import RoutePedestrianDeparture, RoutePedestrianDepartureDict
from .route_pedestrian_notice import RoutePedestrianNotice, RoutePedestrianNoticeDict
from .route_pedestrian_span import RoutePedestrianSpan, RoutePedestrianSpanDict
from .route_pedestrian_summary import RoutePedestrianSummary, RoutePedestrianSummaryDict
from .route_pedestrian_travel_step import RoutePedestrianTravelStep, RoutePedestrianTravelStepDict


class RoutePedestrianLegDetails(SdkBaseModel):
    after_travel_steps: list[RoutePedestrianAfterTravelStep] = Field(alias="AfterTravelSteps")
    """Steps of a leg that must be performed after the travel portion of the leg."""

    arrival: RoutePedestrianArrival = Field(alias="Arrival")
    departure: RoutePedestrianDeparture = Field(alias="Departure")
    notices: list[RoutePedestrianNotice] = Field(alias="Notices")
    """Notices are additional information returned that indicate issues that occurred during route calculation. Not
    supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers."""

    pass_through_waypoints: list[RoutePassThroughWaypoint] = Field(alias="PassThroughWaypoints")
    """Waypoints that were passed through during the leg. This includes the waypoints that were configured with the
    PassThrough option."""

    spans: list[RoutePedestrianSpan] = Field(alias="Spans")
    """Spans that were computed for the requested SpanAdditionalFeatures. Not supported in ap-southeast-1 and
    ap-southeast-5 regions for GrabMaps customers."""

    summary: Optional[RoutePedestrianSummary] = Field(default=UNSET, alias="Summary")
    travel_steps: list[RoutePedestrianTravelStep] = Field(alias="TravelSteps")
    """Steps of a leg that must be performed before the travel portion of the leg."""


class RoutePedestrianLegDetailsDict(TypedDict):
    after_travel_steps: list[RoutePedestrianAfterTravelStepDict]
    arrival: RoutePedestrianArrivalDict
    departure: RoutePedestrianDepartureDict
    notices: list[RoutePedestrianNoticeDict]
    pass_through_waypoints: list[RoutePassThroughWaypointDict]
    spans: list[RoutePedestrianSpanDict]
    summary: NotRequired[RoutePedestrianSummaryDict]
    travel_steps: list[RoutePedestrianTravelStepDict]
