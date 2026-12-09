from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntendedUse(str, Enum):
    """Indicates if the query results will be persisted in customer infrastructure. Defaults to SingleUse (not stored).
    Currently, Autocomplete does not support storage of results."""

    SINGLE_USE = "SingleUse"

    __str__ = str.__str__


IntendedUseOrStr: TypeAlias = Annotated[IntendedUse | str, open_enum_validator(IntendedUse)]
