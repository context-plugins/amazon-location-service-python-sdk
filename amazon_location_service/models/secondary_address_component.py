from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecondaryAddressComponent(SdkBaseModel):
    number: str = Field(alias="Number")
    """Number that uniquely identifies a secondary address."""

    designator: Optional[str] = Field(default=UNSET, alias="Designator")
    """The designator of the secondary address component. Example: Apt."""


class SecondaryAddressComponentDict(TypedDict):
    number: str
    designator: NotRequired[str]
