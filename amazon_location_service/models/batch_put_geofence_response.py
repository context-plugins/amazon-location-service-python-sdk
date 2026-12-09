from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_put_geofence_error import BatchPutGeofenceError, BatchPutGeofenceErrorDict
from .batch_put_geofence_success import BatchPutGeofenceSuccess, BatchPutGeofenceSuccessDict


class BatchPutGeofenceResponse(SdkBaseModel):
    successes: list[BatchPutGeofenceSuccess] = Field(alias="Successes")
    """Contains each geofence that was successfully stored in a geofence collection."""

    errors: list[BatchPutGeofenceError] = Field(alias="Errors")
    """Contains additional error details for each geofence that failed to be stored in a geofence collection."""


class BatchPutGeofenceResponseDict(TypedDict):
    successes: list[BatchPutGeofenceSuccessDict]
    errors: list[BatchPutGeofenceErrorDict]
