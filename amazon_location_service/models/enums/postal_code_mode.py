from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PostalCodeMode(str, Enum):
    """The PostalCodeMode affects how postal code results are returned. If a postal code spans multiple localities and
    this value is empty, partial district or locality information may be returned under a single postal code result
    entry. If it's populated with the value EnumerateSpannedLocalities, all cities in that postal code are returned. If
    it's populated with the value EnumerateSpannedDistricts, all combinations of the postal code with the corresponding
    district and city names are returned."""

    MERGE_ALL_SPANNED_LOCALITIES = "MergeAllSpannedLocalities"
    ENUMERATE_SPANNED_LOCALITIES = "EnumerateSpannedLocalities"
    ENUMERATE_SPANNED_DISTRICTS = "EnumerateSpannedDistricts"

    __str__ = str.__str__


PostalCodeModeOrStr: TypeAlias = Annotated[PostalCodeMode | str, open_enum_validator(PostalCodeMode)]
