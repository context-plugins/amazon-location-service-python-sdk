from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .geofence_geometry import GeofenceGeometry, GeofenceGeometryDict


class GeofencingV0CollectionsGeofencesRequest(SdkBaseModel):
    geometry: GeofenceGeometry = Field(alias="Geometry")
    geofence_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="GeofenceProperties")
    """Associates one of more properties with the geofence. A property is a key-value pair stored with the geofence and
    added to any geofence event triggered with that geofence. Format: "key" : "value"
    """


class GeofencingV0CollectionsGeofencesRequestDict(TypedDict):
    geometry: GeofenceGeometryDict
    geofence_properties: NotRequired[dict[str, str]]
