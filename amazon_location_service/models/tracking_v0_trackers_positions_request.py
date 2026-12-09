from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .device_position_update import DevicePositionUpdate, DevicePositionUpdateDict


class TrackingV0TrackersPositionsRequest(SdkBaseModel):
    updates: list[DevicePositionUpdate] = Field(alias="Updates")
    """Contains the position update details for each device, up to 10 devices."""


class TrackingV0TrackersPositionsRequestDict(TypedDict):
    updates: list[DevicePositionUpdateDict]
