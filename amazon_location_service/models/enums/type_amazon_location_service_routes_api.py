from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonLocationServiceRoutesApi(str, Enum):
    """Type of the step."""

    DEPART = "Depart"
    CONTINUE = "Continue"
    ARRIVE = "Arrive"

    __str__ = str.__str__


TypeAmazonLocationServiceRoutesApiOrStr: TypeAlias = Annotated[
    TypeAmazonLocationServiceRoutesApi | str, open_enum_validator(TypeAmazonLocationServiceRoutesApi)
]
