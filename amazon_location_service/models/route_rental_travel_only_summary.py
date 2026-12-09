from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RouteRentalTravelOnlySummary(SdkBaseModel):
    duration: int = Field(alias="Duration")
    """Duration of the travel portion of the rental leg. Unit: seconds"""


class RouteRentalTravelOnlySummaryDict(TypedDict):
    duration: int
