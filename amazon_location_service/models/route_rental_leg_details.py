from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_attribution import RouteAttribution, RouteAttributionDict
from .route_rental_after_travel_step import RouteRentalAfterTravelStep, RouteRentalAfterTravelStepDict
from .route_rental_agency import RouteRentalAgency, RouteRentalAgencyDict
from .route_rental_arrival import RouteRentalArrival, RouteRentalArrivalDict
from .route_rental_before_travel_step import RouteRentalBeforeTravelStep, RouteRentalBeforeTravelStepDict
from .route_rental_departure import RouteRentalDeparture, RouteRentalDepartureDict
from .route_rental_summary import RouteRentalSummary, RouteRentalSummaryDict
from .route_rental_transport_mode_details import RouteRentalTransportModeDetails, RouteRentalTransportModeDetailsDict
from .route_rental_travel_step import RouteRentalTravelStep, RouteRentalTravelStepDict
from .route_web_link import RouteWebLink, RouteWebLinkDict


class RouteRentalLegDetails(SdkBaseModel):
    after_travel_steps: list[RouteRentalAfterTravelStep] = Field(alias="AfterTravelSteps")
    """Steps of a leg that must be performed after the travel portion of the leg."""

    agency: RouteRentalAgency = Field(alias="Agency")
    arrival: RouteRentalArrival = Field(alias="Arrival")
    attributions: list[RouteAttribution] = Field(alias="Attributions")
    """List of required attributions to display."""

    before_travel_steps: list[RouteRentalBeforeTravelStep] = Field(alias="BeforeTravelSteps")
    """Steps of a leg that must be performed before the travel portion of the leg."""

    booking_web_links: list[RouteWebLink] = Field(alias="BookingWebLinks")
    """Web links to external ticket booking services for the rental."""

    departure: RouteRentalDeparture = Field(alias="Departure")
    summary: Optional[RouteRentalSummary] = Field(default=UNSET, alias="Summary")
    transport: RouteRentalTransportModeDetails = Field(alias="Transport")
    travel_steps: list[RouteRentalTravelStep] = Field(alias="TravelSteps")
    """Steps of a leg that must be performed during the travel portion of the leg."""


class RouteRentalLegDetailsDict(TypedDict):
    after_travel_steps: list[RouteRentalAfterTravelStepDict]
    agency: RouteRentalAgencyDict
    arrival: RouteRentalArrivalDict
    attributions: list[RouteAttributionDict]
    before_travel_steps: list[RouteRentalBeforeTravelStepDict]
    booking_web_links: list[RouteWebLinkDict]
    departure: RouteRentalDepartureDict
    summary: NotRequired[RouteRentalSummaryDict]
    transport: RouteRentalTransportModeDetailsDict
    travel_steps: list[RouteRentalTravelStepDict]
