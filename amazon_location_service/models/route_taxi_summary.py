from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_taxi_overview_summary import RouteTaxiOverviewSummary, RouteTaxiOverviewSummaryDict
from .route_taxi_travel_only_summary import RouteTaxiTravelOnlySummary, RouteTaxiTravelOnlySummaryDict


class RouteTaxiSummary(SdkBaseModel):
    overview: Optional[RouteTaxiOverviewSummary] = Field(default=UNSET, alias="Overview")
    travel_only: Optional[RouteTaxiTravelOnlySummary] = Field(default=UNSET, alias="TravelOnly")


class RouteTaxiSummaryDict(TypedDict):
    overview: NotRequired[RouteTaxiOverviewSummaryDict]
    travel_only: NotRequired[RouteTaxiTravelOnlySummaryDict]
