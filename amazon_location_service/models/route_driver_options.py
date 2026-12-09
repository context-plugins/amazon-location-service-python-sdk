from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_driver_schedule_interval import RouteDriverScheduleInterval, RouteDriverScheduleIntervalDict


class RouteDriverOptions(SdkBaseModel):
    schedule: Optional[list[RouteDriverScheduleInterval]] = Field(default=UNSET, alias="Schedule")
    """Driver work-rest schedule. Stops are added to fulfil the provided rest schedule."""


class RouteDriverOptionsDict(TypedDict):
    schedule: NotRequired[list[RouteDriverScheduleIntervalDict]]
