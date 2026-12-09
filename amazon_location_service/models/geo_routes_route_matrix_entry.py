from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error import ErrorOrStr


class GeoRoutesRouteMatrixEntry(SdkBaseModel):
    distance: int = Field(alias="Distance")
    """The total distance of travel for the route."""

    duration: int = Field(alias="Duration")
    """The expected duration of travel for the route. Unit: seconds"""

    error: Optional[ErrorOrStr] = Field(default=UNSET, alias="Error")
    """Error code that occurred during calculation of the route."""


class GeoRoutesRouteMatrixEntryDict(TypedDict):
    distance: int
    duration: int
    error: NotRequired[ErrorOrStr]
