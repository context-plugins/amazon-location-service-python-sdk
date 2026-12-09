from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RouteFerryTravelOnlySummary(SdkBaseModel):
    duration: int = Field(alias="Duration")
    """Total duration in free flowing traffic, which is the best case or shortest duration possible to cover the leg.
    Unit: seconds"""


class RouteFerryTravelOnlySummaryDict(TypedDict):
    duration: int
