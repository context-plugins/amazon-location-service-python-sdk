from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .autocomplete_address_highlights import AutocompleteAddressHighlights, AutocompleteAddressHighlightsDict
from .highlight import Highlight, HighlightDict


class AutocompleteHighlights(SdkBaseModel):
    title: Optional[list[Highlight]] = Field(default=UNSET, alias="Title")
    """Indicates where the title field in the result matches the input query."""

    address: Optional[AutocompleteAddressHighlights] = Field(default=UNSET, alias="Address")


class AutocompleteHighlightsDict(TypedDict):
    title: NotRequired[list[HighlightDict]]
    address: NotRequired[AutocompleteAddressHighlightsDict]
