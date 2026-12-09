from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .batch_item_error import BatchItemError, BatchItemErrorDict


class BatchUpdateDevicePositionError(SdkBaseModel):
    device_id: str = Field(alias="DeviceId")
    """The device associated with the failed location update."""

    sample_time: RFC3339DateTime = Field(alias="SampleTime")
    """The timestamp at which the device position was determined. Uses ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""

    error: BatchItemError = Field(alias="Error")


class BatchUpdateDevicePositionErrorDict(TypedDict):
    device_id: str
    sample_time: RFC3339DateTime
    error: BatchItemErrorDict
