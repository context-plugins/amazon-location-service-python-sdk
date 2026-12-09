from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .batch_item_error import BatchItemError, BatchItemErrorDict


class BatchEvaluateGeofencesError(SdkBaseModel):
    device_id: str = Field(alias="DeviceId")
    """The device associated with the position evaluation error."""

    sample_time: RFC3339DateTime = Field(alias="SampleTime")
    """Specifies a timestamp for when the error occurred in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ"""

    error: BatchItemError = Field(alias="Error")


class BatchEvaluateGeofencesErrorDict(TypedDict):
    device_id: str
    sample_time: RFC3339DateTime
    error: BatchItemErrorDict
