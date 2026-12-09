from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device_state import DeviceState, DeviceStateDict


class TrackingV0TrackersPositionsVerifyRequest(SdkBaseModel):
    device_state: DeviceState = Field(alias="DeviceState")
    distance_unit: Optional[str] = Field(default=UNSET, alias="DistanceUnit")
    """The distance unit for the verification request. Default Value: Kilometers"""


class TrackingV0TrackersPositionsVerifyRequestDict(TypedDict):
    device_state: DeviceStateDict
    distance_unit: NotRequired[str]
