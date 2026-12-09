from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RouteTransitTravelOnlySummary(SdkBaseModel):
    duration: int = Field(alias="Duration")
    """Duration of the travel portion of the transit leg. Unit: seconds"""


class RouteTransitTravelOnlySummaryDict(TypedDict):
    duration: int
