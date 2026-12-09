from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RouteTaxiOverviewSummary(SdkBaseModel):
    duration: int = Field(alias="Duration")
    """Duration of the entire leg. Unit: seconds"""

    distance: int = Field(alias="Distance")
    """Distance of the entire leg. Unit: meters"""


class RouteTaxiOverviewSummaryDict(TypedDict):
    duration: int
    distance: int
