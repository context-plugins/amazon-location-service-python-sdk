from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GeofencingV0CollectionsDeleteGeofencesRequest(SdkBaseModel):
    geofence_ids: list[str] = Field(alias="GeofenceIds")
    """The batch of geofences to be deleted."""


class GeofencingV0CollectionsDeleteGeofencesRequestDict(TypedDict):
    geofence_ids: list[str]
