from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_device_positions_response_entry import ListDevicePositionsResponseEntry, ListDevicePositionsResponseEntryDict


class ListDevicePositionsResponse(SdkBaseModel):
    entries: list[ListDevicePositionsResponseEntry] = Field(alias="Entries")
    """Contains details about each device's last known position."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token indicating there are additional pages available. You can use the token in a following request
    to fetch the next set of results."""


class ListDevicePositionsResponseDict(TypedDict):
    entries: list[ListDevicePositionsResponseEntryDict]
    next_token: NotRequired[str]
