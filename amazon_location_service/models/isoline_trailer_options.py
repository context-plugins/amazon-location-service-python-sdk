from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IsolineTrailerOptions(SdkBaseModel):
    axle_count: Optional[int] = Field(default=UNSET, alias="AxleCount")
    """The total number of axles across all trailers. Used for weight distribution calculations and road
    restrictions."""

    trailer_count: Optional[int] = Field(default=UNSET, alias="TrailerCount")
    """The number of trailers being pulled. Affects which roads can be used based on local regulations. Default value:
    0"""


class IsolineTrailerOptionsDict(TypedDict):
    axle_count: NotRequired[int]
    trailer_count: NotRequired[int]
