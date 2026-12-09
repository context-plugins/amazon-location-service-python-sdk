from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_item_error import BatchItemError, BatchItemErrorDict


class BatchDeleteGeofenceError(SdkBaseModel):
    geofence_id: str = Field(alias="GeofenceId")
    """The geofence associated with the error message."""

    error: BatchItemError = Field(alias="Error")


class BatchDeleteGeofenceErrorDict(TypedDict):
    geofence_id: str
    error: BatchItemErrorDict
