from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategoryAmazonLocationServiceRoutesApi(str, Enum):
    """The zone category."""

    CONGESTION_PRICING = "CongestionPricing"
    ENVIRONMENTAL = "Environmental"
    VIGNETTE = "Vignette"

    __str__ = str.__str__


CategoryAmazonLocationServiceRoutesApiOrStr: TypeAlias = Annotated[
    CategoryAmazonLocationServiceRoutesApi | str, open_enum_validator(CategoryAmazonLocationServiceRoutesApi)
]
