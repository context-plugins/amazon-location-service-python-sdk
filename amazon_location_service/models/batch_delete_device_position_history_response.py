from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_delete_device_position_history_error import (
    BatchDeleteDevicePositionHistoryError,
    BatchDeleteDevicePositionHistoryErrorDict,
)


class BatchDeleteDevicePositionHistoryResponse(SdkBaseModel):
    errors: list[BatchDeleteDevicePositionHistoryError] = Field(alias="Errors")
    """Contains error details for each device history that failed to delete."""


class BatchDeleteDevicePositionHistoryResponseDict(TypedDict):
    errors: list[BatchDeleteDevicePositionHistoryErrorDict]
