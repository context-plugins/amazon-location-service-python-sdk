from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_attribution import RouteAttribution, RouteAttributionDict
from .route_taxi_after_travel_step import RouteTaxiAfterTravelStep, RouteTaxiAfterTravelStepDict
from .route_taxi_agency import RouteTaxiAgency, RouteTaxiAgencyDict
from .route_taxi_arrival import RouteTaxiArrival, RouteTaxiArrivalDict
from .route_taxi_before_travel_step import RouteTaxiBeforeTravelStep, RouteTaxiBeforeTravelStepDict
from .route_taxi_departure import RouteTaxiDeparture, RouteTaxiDepartureDict
from .route_taxi_notice import RouteTaxiNotice, RouteTaxiNoticeDict
from .route_taxi_summary import RouteTaxiSummary, RouteTaxiSummaryDict
from .route_taxi_transport_mode_details import RouteTaxiTransportModeDetails, RouteTaxiTransportModeDetailsDict
from .route_taxi_travel_step import RouteTaxiTravelStep, RouteTaxiTravelStepDict
from .route_web_link import RouteWebLink, RouteWebLinkDict


class RouteTaxiLegDetails(SdkBaseModel):
    after_travel_steps: list[RouteTaxiAfterTravelStep] = Field(alias="AfterTravelSteps")
    """Steps of a leg that must be performed after the travel portion of the leg."""

    agency: RouteTaxiAgency = Field(alias="Agency")
    arrival: RouteTaxiArrival = Field(alias="Arrival")
    attributions: list[RouteAttribution] = Field(alias="Attributions")
    """List of required attributions to display."""

    before_travel_steps: list[RouteTaxiBeforeTravelStep] = Field(alias="BeforeTravelSteps")
    """Steps of a leg that must be performed before the travel portion of the leg."""

    booking_web_links: list[RouteWebLink] = Field(alias="BookingWebLinks")
    """Web links to external ticket booking services for the taxi."""

    departure: RouteTaxiDeparture = Field(alias="Departure")
    notices: list[RouteTaxiNotice] = Field(alias="Notices")
    """List of notices that indicate issues that occurred during route calculation."""

    summary: Optional[RouteTaxiSummary] = Field(default=UNSET, alias="Summary")
    transport: RouteTaxiTransportModeDetails = Field(alias="Transport")
    travel_steps: list[RouteTaxiTravelStep] = Field(alias="TravelSteps")
    """Steps of a leg that must be performed during the travel portion of the leg."""


class RouteTaxiLegDetailsDict(TypedDict):
    after_travel_steps: list[RouteTaxiAfterTravelStepDict]
    agency: RouteTaxiAgencyDict
    arrival: RouteTaxiArrivalDict
    attributions: list[RouteAttributionDict]
    before_travel_steps: list[RouteTaxiBeforeTravelStepDict]
    booking_web_links: list[RouteWebLinkDict]
    departure: RouteTaxiDepartureDict
    notices: list[RouteTaxiNoticeDict]
    summary: NotRequired[RouteTaxiSummaryDict]
    transport: RouteTaxiTransportModeDetailsDict
    travel_steps: list[RouteTaxiTravelStepDict]
