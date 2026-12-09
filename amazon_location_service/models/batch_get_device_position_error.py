from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_item_error import BatchItemError, BatchItemErrorDict


class BatchGetDevicePositionError(SdkBaseModel):
    device_id: str = Field(alias="DeviceId")
    """The ID of the device that didn't return a position."""

    error: BatchItemError = Field(alias="Error")


class BatchGetDevicePositionErrorDict(TypedDict):
    device_id: str
    error: BatchItemErrorDict
