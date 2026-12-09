from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .device_position_update import DevicePositionUpdate, DevicePositionUpdateDict


class GeofencingV0CollectionsPositionsRequest(SdkBaseModel):
    device_position_updates: list[DevicePositionUpdate] = Field(alias="DevicePositionUpdates")
    """Contains device details for each device to be evaluated against the given geofence collection."""


class GeofencingV0CollectionsPositionsRequestDict(TypedDict):
    device_position_updates: list[DevicePositionUpdateDict]
