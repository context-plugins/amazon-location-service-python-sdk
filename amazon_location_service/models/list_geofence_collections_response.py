from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_geofence_collections_response_entry import (
    ListGeofenceCollectionsResponseEntry,
    ListGeofenceCollectionsResponseEntryDict,
)


class ListGeofenceCollectionsResponse(SdkBaseModel):
    entries: list[ListGeofenceCollectionsResponseEntry] = Field(alias="Entries")
    """Lists the geofence collections that exist in your Amazon Web Services account."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token indicating there are additional pages available. You can use the token in a following request
    to fetch the next set of results."""


class ListGeofenceCollectionsResponseDict(TypedDict):
    entries: list[ListGeofenceCollectionsResponseEntryDict]
    next_token: NotRequired[str]
