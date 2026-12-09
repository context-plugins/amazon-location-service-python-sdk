from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_item_error import BatchItemError, BatchItemErrorDict


class BatchDeleteDevicePositionHistoryError(SdkBaseModel):
    device_id: str = Field(alias="DeviceId")
    """The ID of the device for this position."""

    error: BatchItemError = Field(alias="Error")


class BatchDeleteDevicePositionHistoryErrorDict(TypedDict):
    device_id: str
    error: BatchItemErrorDict
