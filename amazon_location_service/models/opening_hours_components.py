from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OpeningHoursComponents(SdkBaseModel):
    open_time: Optional[str] = Field(default=UNSET, alias="OpenTime")
    """String which represents the opening hours, such as "T070000"."""

    open_duration: Optional[str] = Field(default=UNSET, alias="OpenDuration")
    """String which represents the duration of the opening period, such as "PT12H00M"."""

    recurrence: Optional[str] = Field(default=UNSET, alias="Recurrence")
    """Days or periods when the provided opening hours are in affect. Example: FREQ:DAILY;BYDAY:MO,TU,WE,TH,SU"""


class OpeningHoursComponentsDict(TypedDict):
    open_time: NotRequired[str]
    open_duration: NotRequired[str]
    recurrence: NotRequired[str]
