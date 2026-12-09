from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.preference import PreferenceOrStr
from .translation_name import TranslationName, TranslationNameDict


class AdminNames(SdkBaseModel):
    names: list[TranslationName] = Field(alias="Names")
    """A list of translation names for the administrative address component, including name variants and translations in
    available languages."""

    preference: Optional[PreferenceOrStr] = Field(default=UNSET, alias="Preference")
    """Indicates the preference level of the administrative name. Valid values are Primary and Alternative."""


class AdminNamesDict(TypedDict):
    names: list[TranslationNameDict]
    preference: NotRequired[PreferenceOrStr]
