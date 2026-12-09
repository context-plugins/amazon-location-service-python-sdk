from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .highlight import Highlight, HighlightDict
from .suggest_address_highlights import SuggestAddressHighlights, SuggestAddressHighlightsDict


class SuggestHighlights(SdkBaseModel):
    title: Optional[list[Highlight]] = Field(default=UNSET, alias="Title")
    """Indicates the starting and ending index of the title in the text query that match the found title."""

    address: Optional[SuggestAddressHighlights] = Field(default=UNSET, alias="Address")


class SuggestHighlightsDict(TypedDict):
    title: NotRequired[list[HighlightDict]]
    address: NotRequired[SuggestAddressHighlightsDict]
