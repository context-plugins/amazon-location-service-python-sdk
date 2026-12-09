from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AddressTranslation(str, Enum):
    DISTRICT = "District"
    LOCALITY = "Locality"
    REGION = "Region"
    SUB_REGION = "SubRegion"

    __str__ = str.__str__


AddressTranslationOrStr: TypeAlias = Annotated[AddressTranslation | str, open_enum_validator(AddressTranslation)]
