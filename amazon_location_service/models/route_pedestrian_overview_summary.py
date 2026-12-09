from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RoutePedestrianOverviewSummary(SdkBaseModel):
    distance: int = Field(alias="Distance")
    """Distance of the entire leg. Unit: meters"""

    duration: int = Field(alias="Duration")
    """Duration of the entire leg. Unit: seconds"""


class RoutePedestrianOverviewSummaryDict(TypedDict):
    distance: int
    duration: int
