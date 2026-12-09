from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntendedUseAmazonLocationServicePlacesApi(str, Enum):
    SINGLE_USE = "SingleUse"
    STORAGE = "Storage"

    __str__ = str.__str__


IntendedUseAmazonLocationServicePlacesApiOrStr: TypeAlias = Annotated[
    IntendedUseAmazonLocationServicePlacesApi | str, open_enum_validator(IntendedUseAmazonLocationServicePlacesApi)
]
