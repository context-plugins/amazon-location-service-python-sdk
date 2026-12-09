from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntendedUseV2SearchTextRequest(str, Enum):
    """Indicates if the query results will be persisted in customer infrastructure. Defaults to SingleUse (not stored).
    When storing SearchText responses, you must set this field to Storage to comply with the terms of service. These
    requests will be charged at a higher rate. Please review the user agreement and service pricing structure to
    determine the correct setting for your use case."""

    SINGLE_USE = "SingleUse"
    STORAGE = "Storage"

    __str__ = str.__str__


IntendedUseV2SearchTextRequestOrStr: TypeAlias = Annotated[
    IntendedUseV2SearchTextRequest | str, open_enum_validator(IntendedUseV2SearchTextRequest)
]
