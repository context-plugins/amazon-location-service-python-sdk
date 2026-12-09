from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_update_device_position_error import BatchUpdateDevicePositionError, BatchUpdateDevicePositionErrorDict


class BatchUpdateDevicePositionResponse(SdkBaseModel):
    errors: list[BatchUpdateDevicePositionError] = Field(alias="Errors")
    """Contains error details for each device that failed to update its position."""


class BatchUpdateDevicePositionResponseDict(TypedDict):
    errors: list[BatchUpdateDevicePositionErrorDict]
