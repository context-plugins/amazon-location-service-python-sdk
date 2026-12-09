from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_maps_response_entry import ListMapsResponseEntry, ListMapsResponseEntryDict


class ListMapsResponse(SdkBaseModel):
    entries: list[ListMapsResponseEntry] = Field(alias="Entries")
    """Contains a list of maps in your Amazon Web Services account"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token indicating there are additional pages available. You can use the token in a following request
    to fetch the next set of results."""


class ListMapsResponseDict(TypedDict):
    entries: list[ListMapsResponseEntryDict]
    next_token: NotRequired[str]
