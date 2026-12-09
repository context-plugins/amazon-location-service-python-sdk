from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RouteSpanDynamicSpeedDetails(SdkBaseModel):
    best_case_speed: Optional[float] = Field(default=UNSET, alias="BestCaseSpeed")
    """Estimated speed while traversing the span without traffic congestion. Unit: kilometers per hour"""

    turn_duration: Optional[int] = Field(default=UNSET, alias="TurnDuration")
    """Estimated time to turn from this span into the next. Unit: seconds"""

    typical_speed: Optional[float] = Field(default=UNSET, alias="TypicalSpeed")
    """Estimated speed while traversing the span under typical traffic congestion. Unit: kilometers per hour"""


class RouteSpanDynamicSpeedDetailsDict(TypedDict):
    best_case_speed: NotRequired[float]
    turn_duration: NotRequired[int]
    typical_speed: NotRequired[float]
