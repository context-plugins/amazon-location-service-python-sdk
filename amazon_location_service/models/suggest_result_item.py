from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.suggest_result_item_type import SuggestResultItemTypeOrStr
from .suggest_highlights import SuggestHighlights, SuggestHighlightsDict
from .suggest_place_result import SuggestPlaceResult, SuggestPlaceResultDict
from .suggest_query_result import SuggestQueryResult, SuggestQueryResultDict


class SuggestResultItem(SdkBaseModel):
    title: str = Field(alias="Title")
    """The display title that should be used when presenting this option to the end user."""

    suggest_result_item_type: SuggestResultItemTypeOrStr = Field(alias="SuggestResultItemType")
    """The result type. Place results represent the final result for a point of interest, Query results represent a
    follow up query which can be completed through the SearchText operation."""

    place: Optional[SuggestPlaceResult] = Field(default=UNSET, alias="Place")
    query: Optional[SuggestQueryResult] = Field(default=UNSET, alias="Query")
    highlights: Optional[SuggestHighlights] = Field(default=UNSET, alias="Highlights")


class SuggestResultItemDict(TypedDict):
    title: str
    suggest_result_item_type: SuggestResultItemTypeOrStr
    place: NotRequired[SuggestPlaceResultDict]
    query: NotRequired[SuggestQueryResultDict]
    highlights: NotRequired[SuggestHighlightsDict]
