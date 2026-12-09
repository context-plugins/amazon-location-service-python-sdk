from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RouteIntermodalPedestrianOptions(SdkBaseModel):
    max_distance: Optional[int] = Field(default=UNSET, alias="MaxDistance")
    """Maximum walking distance allowed. Unit: meters"""

    speed: Optional[float] = Field(default=UNSET, alias="Speed")
    """Walking speed. Unit: kilometers per hour"""


class RouteIntermodalPedestrianOptionsDict(TypedDict):
    max_distance: NotRequired[int]
    speed: NotRequired[float]
