from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_get_device_position_error import BatchGetDevicePositionError, BatchGetDevicePositionErrorDict
from .device_position import DevicePosition, DevicePositionDict


class BatchGetDevicePositionResponse(SdkBaseModel):
    errors: list[BatchGetDevicePositionError] = Field(alias="Errors")
    """Contains error details for each device that failed to send its position to the tracker resource."""

    device_positions: list[DevicePosition] = Field(alias="DevicePositions")
    """Contains device position details such as the device ID, position, and timestamps for when the position was
    received and sampled."""


class BatchGetDevicePositionResponseDict(TypedDict):
    errors: list[BatchGetDevicePositionErrorDict]
    device_positions: list[DevicePositionDict]
