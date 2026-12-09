from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RouteVehicleOverviewSummary(SdkBaseModel):
    best_case_duration: Optional[int] = Field(default=UNSET, alias="BestCaseDuration")
    """Total duration in free flowing traffic, which is the best case or shortest duration possible to cover the leg.
    Unit: seconds"""

    distance: int = Field(alias="Distance")
    """Distance of the entire leg. Unit: meters"""

    duration: int = Field(alias="Duration")
    """Duration of the entire leg. Unit: seconds"""

    typical_duration: Optional[int] = Field(default=UNSET, alias="TypicalDuration")
    """Duration of the leg under typical traffic congestion. Unit: seconds"""


class RouteVehicleOverviewSummaryDict(TypedDict):
    best_case_duration: NotRequired[int]
    distance: int
    duration: int
    typical_duration: NotRequired[int]
