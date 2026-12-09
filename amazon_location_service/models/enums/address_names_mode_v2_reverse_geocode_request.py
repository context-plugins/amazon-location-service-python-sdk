from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AddressNamesModeV2ReverseGeocodeRequest(str, Enum):
    """Specifies how address names are returned. When set to Administrative, the service returns the official
    administrative names for address components. Administrative currently applies only to addresses in the United
    States."""

    ADMINISTRATIVE = "Administrative"

    __str__ = str.__str__


AddressNamesModeV2ReverseGeocodeRequestOrStr: TypeAlias = Annotated[
    AddressNamesModeV2ReverseGeocodeRequest | str, open_enum_validator(AddressNamesModeV2ReverseGeocodeRequest)
]
