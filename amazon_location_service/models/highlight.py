from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Highlight(SdkBaseModel):
    start_index: Optional[int] = Field(default=UNSET, alias="StartIndex")
    """Start index of the highlight."""

    end_index: Optional[int] = Field(default=UNSET, alias="EndIndex")
    """End index of the highlight."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The highlight's value."""


class HighlightDict(TypedDict):
    start_index: NotRequired[int]
    end_index: NotRequired[int]
    value: NotRequired[str]
