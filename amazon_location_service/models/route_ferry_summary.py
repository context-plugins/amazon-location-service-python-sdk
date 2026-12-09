from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_ferry_overview_summary import RouteFerryOverviewSummary, RouteFerryOverviewSummaryDict
from .route_ferry_travel_only_summary import RouteFerryTravelOnlySummary, RouteFerryTravelOnlySummaryDict


class RouteFerrySummary(SdkBaseModel):
    overview: Optional[RouteFerryOverviewSummary] = Field(default=UNSET, alias="Overview")
    travel_only: Optional[RouteFerryTravelOnlySummary] = Field(default=UNSET, alias="TravelOnly")


class RouteFerrySummaryDict(TypedDict):
    overview: NotRequired[RouteFerryOverviewSummaryDict]
    travel_only: NotRequired[RouteFerryTravelOnlySummaryDict]
