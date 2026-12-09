from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_ferry_after_travel_step import RouteFerryAfterTravelStep, RouteFerryAfterTravelStepDict
from .route_ferry_arrival import RouteFerryArrival, RouteFerryArrivalDict
from .route_ferry_before_travel_step import RouteFerryBeforeTravelStep, RouteFerryBeforeTravelStepDict
from .route_ferry_departure import RouteFerryDeparture, RouteFerryDepartureDict
from .route_ferry_notice import RouteFerryNotice, RouteFerryNoticeDict
from .route_ferry_span import RouteFerrySpan, RouteFerrySpanDict
from .route_ferry_summary import RouteFerrySummary, RouteFerrySummaryDict
from .route_ferry_travel_step import RouteFerryTravelStep, RouteFerryTravelStepDict
from .route_pass_through_waypoint import RoutePassThroughWaypoint, RoutePassThroughWaypointDict


class RouteFerryLegDetails(SdkBaseModel):
    after_travel_steps: list[RouteFerryAfterTravelStep] = Field(alias="AfterTravelSteps")
    """Steps of a leg that must be performed after the travel portion of the leg."""

    arrival: RouteFerryArrival = Field(alias="Arrival")
    before_travel_steps: list[RouteFerryBeforeTravelStep] = Field(alias="BeforeTravelSteps")
    """Steps of a leg that must be performed before the travel portion of the leg."""

    departure: RouteFerryDeparture = Field(alias="Departure")
    notices: list[RouteFerryNotice] = Field(alias="Notices")
    """Notices are additional information returned that indicate issues that occurred during route calculation."""

    pass_through_waypoints: list[RoutePassThroughWaypoint] = Field(alias="PassThroughWaypoints")
    """Waypoints that were passed through during the leg. This includes the waypoints that were configured with the
    PassThrough option."""

    route_name: Optional[str] = Field(default=UNSET, alias="RouteName")
    """Route name of the ferry line."""

    spans: list[RouteFerrySpan] = Field(alias="Spans")
    """Spans that were computed for the requested SpanAdditionalFeatures."""

    summary: Optional[RouteFerrySummary] = Field(default=UNSET, alias="Summary")
    travel_steps: list[RouteFerryTravelStep] = Field(alias="TravelSteps")
    """Steps of a leg that must be performed before the travel portion of the leg."""


class RouteFerryLegDetailsDict(TypedDict):
    after_travel_steps: list[RouteFerryAfterTravelStepDict]
    arrival: RouteFerryArrivalDict
    before_travel_steps: list[RouteFerryBeforeTravelStepDict]
    departure: RouteFerryDepartureDict
    notices: list[RouteFerryNoticeDict]
    pass_through_waypoints: list[RoutePassThroughWaypointDict]
    route_name: NotRequired[str]
    spans: list[RouteFerrySpanDict]
    summary: NotRequired[RouteFerrySummaryDict]
    travel_steps: list[RouteFerryTravelStepDict]
