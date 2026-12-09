from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RouteDriverScheduleInterval(SdkBaseModel):
    drive_duration: int = Field(alias="DriveDuration")
    """Maximum allowed driving time before stopping to rest. Unit: seconds"""

    rest_duration: int = Field(alias="RestDuration")
    """Resting time before the driver can continue driving. Unit: seconds"""


class RouteDriverScheduleIntervalDict(TypedDict):
    drive_duration: int
    rest_duration: int
