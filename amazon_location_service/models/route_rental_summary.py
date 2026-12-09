from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_rental_overview_summary import RouteRentalOverviewSummary, RouteRentalOverviewSummaryDict
from .route_rental_travel_only_summary import RouteRentalTravelOnlySummary, RouteRentalTravelOnlySummaryDict


class RouteRentalSummary(SdkBaseModel):
    overview: Optional[RouteRentalOverviewSummary] = Field(default=UNSET, alias="Overview")
    travel_only: Optional[RouteRentalTravelOnlySummary] = Field(default=UNSET, alias="TravelOnly")


class RouteRentalSummaryDict(TypedDict):
    overview: NotRequired[RouteRentalOverviewSummaryDict]
    travel_only: NotRequired[RouteRentalTravelOnlySummaryDict]
