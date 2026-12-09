from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeTranslationName(str, Enum):
    """The type of translation name. Valid values are Abbreviation, AreaCode, BaseName, Exonym, Shortened, and
    Synonym."""

    ABBREVIATION = "Abbreviation"
    AREA_CODE = "AreaCode"
    BASE_NAME = "BaseName"
    EXONYM = "Exonym"
    SHORTENED = "Shortened"
    SYNONYM = "Synonym"

    __str__ = str.__str__


TypeTranslationNameOrStr: TypeAlias = Annotated[TypeTranslationName | str, open_enum_validator(TypeTranslationName)]
