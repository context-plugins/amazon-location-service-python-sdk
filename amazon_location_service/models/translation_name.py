from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_translation_name import TypeTranslationNameOrStr


class TranslationName(SdkBaseModel):
    value: str = Field(alias="Value")
    """The translated or alternative name value."""

    language: Optional[str] = Field(default=UNSET, alias="Language")
    """A BCP 47 compliant language code for the translation name."""

    type_: TypeTranslationNameOrStr = Field(alias="Type")
    """The type of translation name. Valid values are Abbreviation, AreaCode, BaseName, Exonym, Shortened, and
    Synonym."""

    primary: Optional[bool] = Field(default=UNSET, alias="Primary")
    """If true, indicates this is the primary name variant for the given language."""

    transliterated: Optional[bool] = Field(default=UNSET, alias="Transliterated")
    """If true, indicates this name is a transliterated version rather than a native script translation."""


class TranslationNameDict(TypedDict):
    value: str
    language: NotRequired[str]
    type_: TypeTranslationNameOrStr
    primary: NotRequired[bool]
    transliterated: NotRequired[bool]
