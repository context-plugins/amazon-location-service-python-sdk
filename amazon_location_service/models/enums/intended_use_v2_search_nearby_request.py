from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntendedUseV2SearchNearbyRequest(str, Enum):
    """Indicates if the query results will be persisted in customer infrastructure. Defaults to SingleUse (not stored).
    Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. When storing SearchNearby
    responses, you must set this field to Storage to comply with the terms of service. These requests will be charged at
    a higher rate. Please review the user agreement and service pricing structure to determine the correct setting for
    your use case."""

    SINGLE_USE = "SingleUse"
    STORAGE = "Storage"

    __str__ = str.__str__


IntendedUseV2SearchNearbyRequestOrStr: TypeAlias = Annotated[
    IntendedUseV2SearchNearbyRequest | str, open_enum_validator(IntendedUseV2SearchNearbyRequest)
]
