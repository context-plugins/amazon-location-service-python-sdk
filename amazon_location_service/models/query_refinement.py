from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class QueryRefinement(SdkBaseModel):
    refined_term: str = Field(alias="RefinedTerm")
    """The term that will be suggested to the user."""

    original_term: str = Field(alias="OriginalTerm")
    """The sub-string of the original query that is replaced by this query term."""

    start_index: int = Field(alias="StartIndex")
    """Start index of the parsed component."""

    end_index: int = Field(alias="EndIndex")
    """End index of the parsed query."""


class QueryRefinementDict(TypedDict):
    refined_term: str
    original_term: str
    start_index: int
    end_index: int
