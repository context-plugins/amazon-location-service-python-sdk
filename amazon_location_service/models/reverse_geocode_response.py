from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reverse_geocode_result_item import ReverseGeocodeResultItem, ReverseGeocodeResultItemDict


class ReverseGeocodeResponse(SdkBaseModel):
    pricing_bucket: str = Field(alias="PricingBucket")
    """The pricing bucket for which the query is charged at. For more information on pricing, please visit Amazon
    Location Service Pricing."""

    result_items: Optional[list[ReverseGeocodeResultItem]] = Field(default=UNSET, alias="ResultItems")
    """List of places or results returned for a query."""


class ReverseGeocodeResponseDict(TypedDict):
    pricing_bucket: str
    result_items: NotRequired[list[ReverseGeocodeResultItemDict]]
