from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .forecasted_event import ForecastedEvent, ForecastedEventDict


class ForecastGeofenceEventsResponse(SdkBaseModel):
    forecasted_events: list[ForecastedEvent] = Field(alias="ForecastedEvents")
    """The list of forecasted events."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token specifying which page of results to return in the response. If no token is provided, the
    default page is the first page."""

    distance_unit: str = Field(alias="DistanceUnit")
    """The distance unit for the forecasted events."""

    speed_unit: str = Field(alias="SpeedUnit")
    """The speed unit for the forecasted events."""


class ForecastGeofenceEventsResponseDict(TypedDict):
    forecasted_events: list[ForecastedEventDict]
    next_token: NotRequired[str]
    distance_unit: str
    speed_unit: str
