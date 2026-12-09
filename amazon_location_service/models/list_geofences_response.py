from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_geofence_response_entry import ListGeofenceResponseEntry, ListGeofenceResponseEntryDict


class ListGeofencesResponse(SdkBaseModel):
    entries: list[ListGeofenceResponseEntry] = Field(alias="Entries")
    """Contains a list of geofences stored in the geofence collection."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token indicating there are additional pages available. You can use the token in a following request
    to fetch the next set of results."""


class ListGeofencesResponseDict(TypedDict):
    entries: list[ListGeofenceResponseEntryDict]
    next_token: NotRequired[str]
