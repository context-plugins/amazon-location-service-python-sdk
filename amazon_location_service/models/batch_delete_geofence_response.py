from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_delete_geofence_error import BatchDeleteGeofenceError, BatchDeleteGeofenceErrorDict


class BatchDeleteGeofenceResponse(SdkBaseModel):
    errors: list[BatchDeleteGeofenceError] = Field(alias="Errors")
    """Contains error details for each geofence that failed to delete."""


class BatchDeleteGeofenceResponseDict(TypedDict):
    errors: list[BatchDeleteGeofenceErrorDict]
