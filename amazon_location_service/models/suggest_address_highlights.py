from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .highlight import Highlight, HighlightDict


class SuggestAddressHighlights(SdkBaseModel):
    label: Optional[list[Highlight]] = Field(default=UNSET, alias="Label")
    """Indicates the starting and ending indexes of the places in the result which were identified to match the
    textQuery. This result is useful for providing emphasis to results where the user query directly matched to make
    selecting the correct result from a list easier for an end user."""


class SuggestAddressHighlightsDict(TypedDict):
    label: NotRequired[list[HighlightDict]]
