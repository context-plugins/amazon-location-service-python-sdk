from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PostalCodeType(str, Enum):
    """The postal code type."""

    USPS_ZIP = "UspsZip"
    USPS_ZIP_PLUS4 = "UspsZipPlus4"

    __str__ = str.__str__


PostalCodeTypeOrStr: TypeAlias = Annotated[PostalCodeType | str, open_enum_validator(PostalCodeType)]
