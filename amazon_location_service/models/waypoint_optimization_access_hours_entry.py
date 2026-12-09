from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.day_of_week import DayOfWeekOrStr


class WaypointOptimizationAccessHoursEntry(SdkBaseModel):
    day_of_week: DayOfWeekOrStr = Field(alias="DayOfWeek")
    """Day of the week."""

    time_of_day: str = Field(alias="TimeOfDay")
    """Time of the day."""


class WaypointOptimizationAccessHoursEntryDict(TypedDict):
    day_of_week: DayOfWeekOrStr
    time_of_day: str
