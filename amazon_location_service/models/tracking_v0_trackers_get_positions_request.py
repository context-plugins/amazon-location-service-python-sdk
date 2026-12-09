from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TrackingV0TrackersGetPositionsRequest(SdkBaseModel):
    device_ids: list[str] = Field(alias="DeviceIds")
    """Devices whose position you want to retrieve. For example, for two devices:
    device-ids=DeviceId1&amp;device-ids=DeviceId2"""


class TrackingV0TrackersGetPositionsRequestDict(TypedDict):
    device_ids: list[str]
