from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .search_nearby_result_item import SearchNearbyResultItem, SearchNearbyResultItemDict


class SearchNearbyResponse(SdkBaseModel):
    pricing_bucket: str = Field(alias="PricingBucket")
    """The pricing bucket for which the query is charged at. For more information on pricing, please visit Amazon
    Location Service Pricing."""

    result_items: Optional[list[SearchNearbyResultItem]] = Field(default=UNSET, alias="ResultItems")
    """List of places or results returned for a query."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page."""


class SearchNearbyResponseDict(TypedDict):
    pricing_bucket: str
    result_items: NotRequired[list[SearchNearbyResultItemDict]]
    next_token: NotRequired[str]
