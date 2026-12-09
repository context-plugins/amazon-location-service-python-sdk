from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTrackerConsumersResponse(SdkBaseModel):
    consumer_arns: list[str] = Field(alias="ConsumerArns")
    """Contains the list of geofence collection ARNs associated to the tracker resource."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token indicating there are additional pages available. You can use the token in a following request
    to fetch the next set of results."""


class ListTrackerConsumersResponseDict(TypedDict):
    consumer_arns: list[str]
    next_token: NotRequired[str]
