from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .geofence_geometry import GeofenceGeometry, GeofenceGeometryDict


class ListGeofenceResponseEntry(SdkBaseModel):
    geofence_id: str = Field(alias="GeofenceId")
    """The geofence identifier."""

    geometry: GeofenceGeometry = Field(alias="Geometry")
    status: str = Field(alias="Status")
    """Identifies the state of the geofence. A geofence will hold one of the following states: ACTIVE — The geofence has
    been indexed by the system. PENDING — The geofence is being processed by the system. FAILED — The geofence failed to
    be indexed by the system. DELETED — The geofence has been deleted from the system index. DELETING — The geofence is
    being deleted from the system index."""

    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The timestamp for when the geofence was stored in a geofence collection in ISO 8601 format:
    YYYY-MM-DDThh:mm:ss.sssZ"""

    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """The timestamp for when the geofence was last updated in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ"""

    geofence_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="GeofenceProperties")
    """User defined properties of the geofence. A property is a key-value pair stored with the geofence and added to any
    geofence event triggered with that geofence. Format: "key" : "value"
    """


class ListGeofenceResponseEntryDict(TypedDict):
    geofence_id: str
    geometry: GeofenceGeometryDict
    status: str
    create_time: RFC3339DateTime
    update_time: RFC3339DateTime
    geofence_properties: NotRequired[dict[str, str]]
