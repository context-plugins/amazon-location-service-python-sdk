from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ParsedQuerySecondaryAddressComponent(SdkBaseModel):
    start_index: int = Field(alias="StartIndex")
    """Start index of the parsed secondary address component in the query text."""

    end_index: int = Field(alias="EndIndex")
    """End index of the parsed secondary address component in the query text."""

    value: str = Field(alias="Value")
    """Value of the parsed secondary address component."""

    number: str = Field(alias="Number")
    """Secondary address number provided in the query."""

    designator: str = Field(alias="Designator")
    """Secondary address designator provided in the query."""


class ParsedQuerySecondaryAddressComponentDict(TypedDict):
    start_index: int
    end_index: int
    value: str
    number: str
    designator: str
