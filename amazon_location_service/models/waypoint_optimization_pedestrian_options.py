from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WaypointOptimizationPedestrianOptions(SdkBaseModel):
    speed: Optional[float] = Field(default=UNSET, alias="Speed")
    """Walking speed. Unit: kilometers per hour"""


class WaypointOptimizationPedestrianOptionsDict(TypedDict):
    speed: NotRequired[float]
