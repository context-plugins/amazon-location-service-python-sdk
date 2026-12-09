from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RoutePedestrianTravelOnlySummary(SdkBaseModel):
    duration: int = Field(alias="Duration")
    """Duration of the step. Unit: seconds"""


class RoutePedestrianTravelOnlySummaryDict(TypedDict):
    duration: int
