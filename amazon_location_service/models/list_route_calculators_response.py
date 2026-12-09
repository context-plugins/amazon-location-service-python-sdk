from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_route_calculators_response_entry import (
    ListRouteCalculatorsResponseEntry,
    ListRouteCalculatorsResponseEntryDict,
)


class ListRouteCalculatorsResponse(SdkBaseModel):
    entries: list[ListRouteCalculatorsResponseEntry] = Field(alias="Entries")
    """Lists the route calculator resources that exist in your Amazon Web Services account"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token indicating there are additional pages available. You can use the token in a subsequent request
    to fetch the next set of results."""


class ListRouteCalculatorsResponseDict(TypedDict):
    entries: list[ListRouteCalculatorsResponseEntryDict]
    next_token: NotRequired[str]
