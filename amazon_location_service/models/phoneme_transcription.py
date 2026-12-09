from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PhonemeTranscription(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """Value which indicates how to pronounce the value."""

    language: Optional[str] = Field(default=UNSET, alias="Language")
    """A list of BCP 47 compliant language codes for the results to be rendered in. If there is no data for the result
    in the requested language, data will be returned in the default language for the entry."""

    preferred: Optional[bool] = Field(default=UNSET, alias="Preferred")
    """Boolean which indicates if it the preferred pronunciation."""


class PhonemeTranscriptionDict(TypedDict):
    value: NotRequired[str]
    language: NotRequired[str]
    preferred: NotRequired[bool]
