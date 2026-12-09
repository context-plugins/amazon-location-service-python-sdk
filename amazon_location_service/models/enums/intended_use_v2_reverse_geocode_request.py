from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntendedUseV2ReverseGeocodeRequest(str, Enum):
    """Indicates if the query results will be persisted in customer infrastructure. Defaults to SingleUse (not stored).
    When storing ReverseGeocode responses, you must set this field to Storage to comply with the terms of service. These
    requests will be charged at a higher rate. Please review the user agreement and service pricing structure to
    determine the correct setting for your use case."""

    SINGLE_USE = "SingleUse"
    STORAGE = "Storage"

    __str__ = str.__str__


IntendedUseV2ReverseGeocodeRequestOrStr: TypeAlias = Annotated[
    IntendedUseV2ReverseGeocodeRequest | str, open_enum_validator(IntendedUseV2ReverseGeocodeRequest)
]
