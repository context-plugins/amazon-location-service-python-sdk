from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class PutGeofenceResponse(SdkBaseModel):
    geofence_id: str = Field(alias="GeofenceId")
    """The geofence identifier entered in the request."""

    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The timestamp for when the geofence was created in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ"""

    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """The timestamp for when the geofence was last updated in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ"""


class PutGeofenceResponseDict(TypedDict):
    geofence_id: str
    create_time: RFC3339DateTime
    update_time: RFC3339DateTime
