from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_matrix_entry_error import RouteMatrixEntryError, RouteMatrixEntryErrorDict


class RouteMatrixEntry(SdkBaseModel):
    distance: Optional[float] = Field(default=UNSET, alias="Distance")
    """The total distance of travel for the route."""

    duration_seconds: Optional[float] = Field(default=UNSET, alias="DurationSeconds")
    """The expected duration of travel for the route."""

    error: Optional[RouteMatrixEntryError] = Field(default=UNSET, alias="Error")


class RouteMatrixEntryDict(TypedDict):
    distance: NotRequired[float]
    duration_seconds: NotRequired[float]
    error: NotRequired[RouteMatrixEntryErrorDict]
