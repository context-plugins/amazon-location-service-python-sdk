from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Country(SdkBaseModel):
    code2: Optional[str] = Field(default=UNSET, alias="Code2")
    """Country, represented by its alpha 2-character code."""

    code3: Optional[str] = Field(default=UNSET, alias="Code3")
    """Country, represented by its alpha t-character code."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Name of the country."""


class CountryDict(TypedDict):
    code2: NotRequired[str]
    code3: NotRequired[str]
    name: NotRequired[str]
