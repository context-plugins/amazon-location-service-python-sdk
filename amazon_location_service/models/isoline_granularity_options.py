from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IsolineGranularityOptions(SdkBaseModel):
    max_points: Optional[int] = Field(default=UNSET, alias="MaxPoints")
    """The maximum number of points used to define each isoline. Higher values create smoother, more detailed shapes."""

    max_resolution: Optional[int] = Field(default=UNSET, alias="MaxResolution")
    """The maximum distance in meters between points along the isoline. Smaller values create more detailed shapes.
    Unit: meters"""


class IsolineGranularityOptionsDict(TypedDict):
    max_points: NotRequired[int]
    max_resolution: NotRequired[int]
