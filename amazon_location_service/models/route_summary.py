from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_toll_summary import RouteTollSummary, RouteTollSummaryDict


class RouteSummary(SdkBaseModel):
    distance: Optional[int] = Field(default=UNSET, alias="Distance")
    """Distance of the route."""

    duration: Optional[int] = Field(default=UNSET, alias="Duration")
    """Duration of the route. Unit: seconds"""

    tolls: Optional[RouteTollSummary] = Field(default=UNSET, alias="Tolls")


class RouteSummaryDict(TypedDict):
    distance: NotRequired[int]
    duration: NotRequired[int]
    tolls: NotRequired[RouteTollSummaryDict]
