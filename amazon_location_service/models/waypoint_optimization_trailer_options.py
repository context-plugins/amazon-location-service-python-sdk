from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WaypointOptimizationTrailerOptions(SdkBaseModel):
    trailer_count: Optional[int] = Field(default=UNSET, alias="TrailerCount")
    """Number of trailers attached to the vehicle. Default value: 0"""


class WaypointOptimizationTrailerOptionsDict(TypedDict):
    trailer_count: NotRequired[int]
