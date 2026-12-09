from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_put_geofence_request_entry import BatchPutGeofenceRequestEntry, BatchPutGeofenceRequestEntryDict


class GeofencingV0CollectionsPutGeofencesRequest(SdkBaseModel):
    entries: list[BatchPutGeofenceRequestEntry] = Field(alias="Entries")
    """The batch of geofences to be stored in a geofence collection."""


class GeofencingV0CollectionsPutGeofencesRequestDict(TypedDict):
    entries: list[BatchPutGeofenceRequestEntryDict]
