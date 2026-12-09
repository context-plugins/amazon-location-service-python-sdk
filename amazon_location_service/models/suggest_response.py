from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query_refinement import QueryRefinement, QueryRefinementDict
from .suggest_result_item import SuggestResultItem, SuggestResultItemDict


class SuggestResponse(SdkBaseModel):
    pricing_bucket: str = Field(alias="PricingBucket")
    """The pricing bucket for which the query is charged at. For more information on pricing, please visit Amazon
    Location Service Pricing."""

    result_items: Optional[list[SuggestResultItem]] = Field(default=UNSET, alias="ResultItems")
    """List of places or results returned for a query."""

    query_refinements: Optional[list[QueryRefinement]] = Field(default=UNSET, alias="QueryRefinements")
    """Maximum number of query terms to be returned for use with a search text query. Not available in ap-southeast-1
    and ap-southeast-5 regions for GrabMaps customers."""


class SuggestResponseDict(TypedDict):
    pricing_bucket: str
    result_items: NotRequired[list[SuggestResultItemDict]]
    query_refinements: NotRequired[list[QueryRefinementDict]]
