from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_trackers_response_entry import ListTrackersResponseEntry, ListTrackersResponseEntryDict


class ListTrackersResponse(SdkBaseModel):
    entries: list[ListTrackersResponseEntry] = Field(alias="Entries")
    """Contains tracker resources in your Amazon Web Services account. Details include tracker name, description and
    timestamps for when the tracker was created and last updated."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token indicating there are additional pages available. You can use the token in a following request
    to fetch the next set of results."""


class ListTrackersResponseDict(TypedDict):
    entries: list[ListTrackersResponseEntryDict]
    next_token: NotRequired[str]
