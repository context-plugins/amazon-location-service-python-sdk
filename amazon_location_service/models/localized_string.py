from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LocalizedString(SdkBaseModel):
    language: Optional[str] = Field(default=UNSET, alias="Language")
    """A list of BCP 47 compliant language codes for the results to be rendered in. The request uses the regional
    default as the fallback if the requested language can't be provided."""

    value: str = Field(alias="Value")
    """The value of the localized string."""


class LocalizedStringDict(TypedDict):
    language: NotRequired[str]
    value: str
