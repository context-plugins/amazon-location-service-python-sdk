from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .search_for_position_result import SearchForPositionResult, SearchForPositionResultDict
from .search_place_index_for_position_summary import (
    SearchPlaceIndexForPositionSummary,
    SearchPlaceIndexForPositionSummaryDict,
)


class SearchPlaceIndexForPositionResponse(SdkBaseModel):
    summary: SearchPlaceIndexForPositionSummary = Field(alias="Summary")
    results: list[SearchForPositionResult] = Field(alias="Results")
    """Returns a list of Places closest to the specified position. Each result contains additional information about the
    Places returned."""


class SearchPlaceIndexForPositionResponseDict(TypedDict):
    summary: SearchPlaceIndexForPositionSummaryDict
    results: list[SearchForPositionResultDict]
