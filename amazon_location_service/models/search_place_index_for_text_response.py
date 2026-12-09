from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .search_for_text_result import SearchForTextResult, SearchForTextResultDict
from .search_place_index_for_text_summary import SearchPlaceIndexForTextSummary, SearchPlaceIndexForTextSummaryDict


class SearchPlaceIndexForTextResponse(SdkBaseModel):
    summary: SearchPlaceIndexForTextSummary = Field(alias="Summary")
    results: list[SearchForTextResult] = Field(alias="Results")
    """A list of Places matching the input text. Each result contains additional information about the specific point of
    interest. Not all response properties are included with all responses. Some properties may only be returned by
    specific data partners."""


class SearchPlaceIndexForTextResponseDict(TypedDict):
    summary: SearchPlaceIndexForTextSummaryDict
    results: list[SearchForTextResultDict]
