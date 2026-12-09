from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SuggestResultItemType(str, Enum):
    """The result type. Place results represent the final result for a point of interest, Query results represent a
    follow up query which can be completed through the SearchText operation."""

    PLACE = "Place"
    QUERY = "Query"

    __str__ = str.__str__


SuggestResultItemTypeOrStr: TypeAlias = Annotated[
    SuggestResultItemType | str, open_enum_validator(SuggestResultItemType)
]
