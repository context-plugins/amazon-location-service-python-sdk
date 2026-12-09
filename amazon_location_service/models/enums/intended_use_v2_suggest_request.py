from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntendedUseV2SuggestRequest(str, Enum):
    """Indicates if the query results will be persisted in customer infrastructure. Defaults to SingleUse (not stored).
    Currently, Suggest does not support storage of results."""

    SINGLE_USE = "SingleUse"

    __str__ = str.__str__


IntendedUseV2SuggestRequestOrStr: TypeAlias = Annotated[
    IntendedUseV2SuggestRequest | str, open_enum_validator(IntendedUseV2SuggestRequest)
]
