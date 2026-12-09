from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TrackingV0TrackersDeletePositionsRequest(SdkBaseModel):
    device_ids: list[str] = Field(alias="DeviceIds")
    """Devices whose position history you want to delete. For example, for two devices: “DeviceIds” :
    [DeviceId1,DeviceId2]"""


class TrackingV0TrackersDeletePositionsRequestDict(TypedDict):
    device_ids: list[str]
