from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .search_for_suggestions_result import SearchForSuggestionsResult, SearchForSuggestionsResultDict
from .search_place_index_for_suggestions_summary import (
    SearchPlaceIndexForSuggestionsSummary,
    SearchPlaceIndexForSuggestionsSummaryDict,
)


class SearchPlaceIndexForSuggestionsResponse(SdkBaseModel):
    summary: SearchPlaceIndexForSuggestionsSummary = Field(alias="Summary")
    results: list[SearchForSuggestionsResult] = Field(alias="Results")
    """A list of place suggestions that best match the search text."""


class SearchPlaceIndexForSuggestionsResponseDict(TypedDict):
    summary: SearchPlaceIndexForSuggestionsSummaryDict
    results: list[SearchForSuggestionsResultDict]
