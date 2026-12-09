from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .geocode_result_item import GeocodeResultItem, GeocodeResultItemDict


class GeocodeResponse(SdkBaseModel):
    pricing_bucket: str = Field(alias="PricingBucket")
    """The pricing bucket for which the query is charged at, or the maximum pricing bucket when the query is charged per
    item within the query. For more information on pricing, please visit Amazon Location Service Pricing."""

    result_items: Optional[list[GeocodeResultItem]] = Field(default=UNSET, alias="ResultItems")
    """List of places or results returned for a query."""


class GeocodeResponseDict(TypedDict):
    pricing_bucket: str
    result_items: NotRequired[list[GeocodeResultItemDict]]
