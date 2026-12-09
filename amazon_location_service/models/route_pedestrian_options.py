from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RoutePedestrianOptions(SdkBaseModel):
    speed: Optional[float] = Field(default=UNSET, alias="Speed")
    """Walking speed in Kilometers per hour."""


class RoutePedestrianOptionsDict(TypedDict):
    speed: NotRequired[float]
