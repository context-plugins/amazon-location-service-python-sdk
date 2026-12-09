from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_pedestrian_overview_summary import RoutePedestrianOverviewSummary, RoutePedestrianOverviewSummaryDict
from .route_pedestrian_travel_only_summary import RoutePedestrianTravelOnlySummary, RoutePedestrianTravelOnlySummaryDict


class RoutePedestrianSummary(SdkBaseModel):
    overview: Optional[RoutePedestrianOverviewSummary] = Field(default=UNSET, alias="Overview")
    travel_only: Optional[RoutePedestrianTravelOnlySummary] = Field(default=UNSET, alias="TravelOnly")


class RoutePedestrianSummaryDict(TypedDict):
    overview: NotRequired[RoutePedestrianOverviewSummaryDict]
    travel_only: NotRequired[RoutePedestrianTravelOnlySummaryDict]
