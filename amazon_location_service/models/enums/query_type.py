from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QueryType(str, Enum):
    """The query type. Category queries will search for places which have an entry matching the given category, for
    example "doctor office". BusinessChain queries will search for instances of a given business. Not supported in
    ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers."""

    CATEGORY = "Category"
    BUSINESS_CHAIN = "BusinessChain"

    __str__ = str.__str__


QueryTypeOrStr: TypeAlias = Annotated[QueryType | str, open_enum_validator(QueryType)]
