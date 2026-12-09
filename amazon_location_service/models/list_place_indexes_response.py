from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_place_indexes_response_entry import ListPlaceIndexesResponseEntry, ListPlaceIndexesResponseEntryDict


class ListPlaceIndexesResponse(SdkBaseModel):
    entries: list[ListPlaceIndexesResponseEntry] = Field(alias="Entries")
    """Lists the place index resources that exist in your Amazon Web Services account"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token indicating that there are additional pages available. You can use the token in a new request
    to fetch the next page of results."""


class ListPlaceIndexesResponseDict(TypedDict):
    entries: list[ListPlaceIndexesResponseEntryDict]
    next_token: NotRequired[str]
