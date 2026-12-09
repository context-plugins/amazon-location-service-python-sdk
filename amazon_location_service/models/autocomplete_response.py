from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .autocomplete_result_item import AutocompleteResultItem, AutocompleteResultItemDict


class AutocompleteResponse(SdkBaseModel):
    pricing_bucket: str = Field(alias="PricingBucket")
    """The pricing bucket for which the query is charged at. For more information on pricing, please visit Amazon
    Location Service Pricing."""

    result_items: Optional[list[AutocompleteResultItem]] = Field(default=UNSET, alias="ResultItems")
    """List of places or results returned for a query."""


class AutocompleteResponseDict(TypedDict):
    pricing_bucket: str
    result_items: NotRequired[list[AutocompleteResultItemDict]]
