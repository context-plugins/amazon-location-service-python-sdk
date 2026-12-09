from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AddressNamesModeAmazonLocationServicePlacesApi(str, Enum):
    ADMINISTRATIVE = "Administrative"

    __str__ = str.__str__


AddressNamesModeAmazonLocationServicePlacesApiOrStr: TypeAlias = Annotated[
    AddressNamesModeAmazonLocationServicePlacesApi | str,
    open_enum_validator(AddressNamesModeAmazonLocationServicePlacesApi),
]
