from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_attribution import RouteAttribution, RouteAttributionDict
from .route_pass_through_waypoint import RoutePassThroughWaypoint, RoutePassThroughWaypointDict
from .route_transit_after_travel_step import RouteTransitAfterTravelStep, RouteTransitAfterTravelStepDict
from .route_transit_agency import RouteTransitAgency, RouteTransitAgencyDict
from .route_transit_arrival import RouteTransitArrival, RouteTransitArrivalDict
from .route_transit_before_travel_step import RouteTransitBeforeTravelStep, RouteTransitBeforeTravelStepDict
from .route_transit_departure import RouteTransitDeparture, RouteTransitDepartureDict
from .route_transit_incident import RouteTransitIncident, RouteTransitIncidentDict
from .route_transit_intermediate_stop import RouteTransitIntermediateStop, RouteTransitIntermediateStopDict
from .route_transit_next_departure import RouteTransitNextDeparture, RouteTransitNextDepartureDict
from .route_transit_notice import RouteTransitNotice, RouteTransitNoticeDict
from .route_transit_span import RouteTransitSpan, RouteTransitSpanDict
from .route_transit_summary import RouteTransitSummary, RouteTransitSummaryDict
from .route_transit_transport_mode_details import RouteTransitTransportModeDetails, RouteTransitTransportModeDetailsDict
from .route_transit_travel_step import RouteTransitTravelStep, RouteTransitTravelStepDict
from .route_web_link import RouteWebLink, RouteWebLinkDict


class RouteTransitLegDetails(SdkBaseModel):
    after_travel_steps: list[RouteTransitAfterTravelStep] = Field(alias="AfterTravelSteps")
    """Steps of a leg that must be performed after the travel portion of the leg."""

    agency: Optional[RouteTransitAgency] = Field(default=UNSET, alias="Agency")
    arrival: RouteTransitArrival = Field(alias="Arrival")
    attributions: list[RouteAttribution] = Field(alias="Attributions")
    """List of required attributions to display."""

    before_travel_steps: list[RouteTransitBeforeTravelStep] = Field(alias="BeforeTravelSteps")
    """Steps of a leg that must be performed before the travel portion of the leg."""

    booking_web_links: list[RouteWebLink] = Field(alias="BookingWebLinks")
    """Web links to external ticket booking services for the transit."""

    departure: RouteTransitDeparture = Field(alias="Departure")
    incidents: list[RouteTransitIncident] = Field(alias="Incidents")
    """Incidents affecting this leg of the transit route."""

    intermediate_stops: list[RouteTransitIntermediateStop] = Field(alias="IntermediateStops")
    """Intermediate stops between departure and destination of the transit route."""

    next_departures: list[RouteTransitNextDeparture] = Field(alias="NextDepartures")
    """List of next departures that cover the same section of the route."""

    notices: list[RouteTransitNotice] = Field(alias="Notices")
    """List of notices that indicate issues that occurred during route calculation."""

    pass_through_waypoints: list[RoutePassThroughWaypoint] = Field(alias="PassThroughWaypoints")
    """Waypoints that were passed through during the leg. This includes the waypoints that were configured with the
    PassThrough option. Not populated when the TravelMode is Transit or Intermodal."""

    spans: list[RouteTransitSpan] = Field(alias="Spans")
    """Spans that were computed for the requested SpanAdditionalFeatures. Not populated when the TravelMode is Transit
    or Intermodal."""

    summary: Optional[RouteTransitSummary] = Field(default=UNSET, alias="Summary")
    transport: RouteTransitTransportModeDetails = Field(alias="Transport")
    travel_steps: list[RouteTransitTravelStep] = Field(alias="TravelSteps")
    """Steps of a leg that must be performed during the travel portion of the leg."""


class RouteTransitLegDetailsDict(TypedDict):
    after_travel_steps: list[RouteTransitAfterTravelStepDict]
    agency: NotRequired[RouteTransitAgencyDict]
    arrival: RouteTransitArrivalDict
    attributions: list[RouteAttributionDict]
    before_travel_steps: list[RouteTransitBeforeTravelStepDict]
    booking_web_links: list[RouteWebLinkDict]
    departure: RouteTransitDepartureDict
    incidents: list[RouteTransitIncidentDict]
    intermediate_stops: list[RouteTransitIntermediateStopDict]
    next_departures: list[RouteTransitNextDepartureDict]
    notices: list[RouteTransitNoticeDict]
    pass_through_waypoints: list[RoutePassThroughWaypointDict]
    spans: list[RouteTransitSpanDict]
    summary: NotRequired[RouteTransitSummaryDict]
    transport: RouteTransitTransportModeDetailsDict
    travel_steps: list[RouteTransitTravelStepDict]
