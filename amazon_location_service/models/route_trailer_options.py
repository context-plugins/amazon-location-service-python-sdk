from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RouteTrailerOptions(SdkBaseModel):
    axle_count: Optional[int] = Field(default=UNSET, alias="AxleCount")
    """Total number of axles of the vehicle."""

    trailer_count: Optional[int] = Field(default=UNSET, alias="TrailerCount")
    """Number of trailers attached to the vehicle. Default value: 0"""


class RouteTrailerOptionsDict(TypedDict):
    axle_count: NotRequired[int]
    trailer_count: NotRequired[int]
