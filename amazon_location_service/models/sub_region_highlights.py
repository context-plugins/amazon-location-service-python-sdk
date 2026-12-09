from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .highlight import Highlight, HighlightDict


class SubRegionHighlights(SdkBaseModel):
    code: Optional[list[Highlight]] = Field(default=UNSET, alias="Code")
    """Indicates the starting and ending index of the sub-region in the text query that match the found title."""

    name: Optional[list[Highlight]] = Field(default=UNSET, alias="Name")
    """Indicates the starting and ending index of the name in the text query that match the found title."""


class SubRegionHighlightsDict(TypedDict):
    code: NotRequired[list[HighlightDict]]
    name: NotRequired[list[HighlightDict]]
