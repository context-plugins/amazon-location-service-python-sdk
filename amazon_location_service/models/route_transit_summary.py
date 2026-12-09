from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_transit_overview_summary import RouteTransitOverviewSummary, RouteTransitOverviewSummaryDict
from .route_transit_travel_only_summary import RouteTransitTravelOnlySummary, RouteTransitTravelOnlySummaryDict


class RouteTransitSummary(SdkBaseModel):
    overview: Optional[RouteTransitOverviewSummary] = Field(default=UNSET, alias="Overview")
    travel_only: Optional[RouteTransitTravelOnlySummary] = Field(default=UNSET, alias="TravelOnly")


class RouteTransitSummaryDict(TypedDict):
    overview: NotRequired[RouteTransitOverviewSummaryDict]
    travel_only: NotRequired[RouteTransitTravelOnlySummaryDict]
