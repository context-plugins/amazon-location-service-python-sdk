from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RouteTaxiTravelOnlySummary(SdkBaseModel):
    duration: int = Field(alias="Duration")
    """Duration of the travel portion of the taxi leg. Unit: seconds"""


class RouteTaxiTravelOnlySummaryDict(TypedDict):
    duration: int
