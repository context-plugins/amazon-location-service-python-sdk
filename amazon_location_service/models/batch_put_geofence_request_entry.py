from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .geofence_geometry import GeofenceGeometry, GeofenceGeometryDict


class BatchPutGeofenceRequestEntry(SdkBaseModel):
    geofence_id: str = Field(alias="GeofenceId")
    """The identifier for the geofence to be stored in a given geofence collection."""

    geometry: GeofenceGeometry = Field(alias="Geometry")
    geofence_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="GeofenceProperties")
    """Associates one of more properties with the geofence. A property is a key-value pair stored with the geofence and
    added to any geofence event triggered with that geofence. Format: "key" : "value"
    """


class BatchPutGeofenceRequestEntryDict(TypedDict):
    geofence_id: str
    geometry: GeofenceGeometryDict
    geofence_properties: NotRequired[dict[str, str]]
