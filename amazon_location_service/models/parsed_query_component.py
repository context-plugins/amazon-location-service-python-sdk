from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ParsedQueryComponent(SdkBaseModel):
    start_index: Optional[int] = Field(default=UNSET, alias="StartIndex")
    """Start index of the parsed query component."""

    end_index: Optional[int] = Field(default=UNSET, alias="EndIndex")
    """End index of the parsed query component."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """Value of the parsed query component."""

    query_component: Optional[str] = Field(default=UNSET, alias="QueryComponent")
    """The address component that the parsed query component corresponds to."""


class ParsedQueryComponentDict(TypedDict):
    start_index: NotRequired[int]
    end_index: NotRequired[int]
    value: NotRequired[str]
    query_component: NotRequired[str]
