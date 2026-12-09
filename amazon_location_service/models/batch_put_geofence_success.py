from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class BatchPutGeofenceSuccess(SdkBaseModel):
    geofence_id: str = Field(alias="GeofenceId")
    """The geofence successfully stored in a geofence collection."""

    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The timestamp for when the geofence was stored in a geofence collection in ISO 8601 format:
    YYYY-MM-DDThh:mm:ss.sssZ"""

    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """The timestamp for when the geofence was last updated in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ"""


class BatchPutGeofenceSuccessDict(TypedDict):
    geofence_id: str
    create_time: RFC3339DateTime
    update_time: RFC3339DateTime
