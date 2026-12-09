from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_vehicle_overview_summary import RouteVehicleOverviewSummary, RouteVehicleOverviewSummaryDict
from .route_vehicle_travel_only_summary import RouteVehicleTravelOnlySummary, RouteVehicleTravelOnlySummaryDict


class RouteVehicleSummary(SdkBaseModel):
    overview: Optional[RouteVehicleOverviewSummary] = Field(default=UNSET, alias="Overview")
    travel_only: Optional[RouteVehicleTravelOnlySummary] = Field(default=UNSET, alias="TravelOnly")


class RouteVehicleSummaryDict(TypedDict):
    overview: NotRequired[RouteVehicleOverviewSummaryDict]
    travel_only: NotRequired[RouteVehicleTravelOnlySummaryDict]
