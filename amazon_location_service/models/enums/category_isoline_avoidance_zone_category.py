from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategoryIsolineAvoidanceZoneCategory(str, Enum):
    """The type of regulated zone: CongestionPricing for toll zones based on traffic levels, Environmental for
    low-emission zones, or Vignette for areas requiring special permits or stickers."""

    CONGESTION_PRICING = "CongestionPricing"
    ENVIRONMENTAL = "Environmental"
    VIGNETTE = "Vignette"

    __str__ = str.__str__


CategoryIsolineAvoidanceZoneCategoryOrStr: TypeAlias = Annotated[
    CategoryIsolineAvoidanceZoneCategory | str, open_enum_validator(CategoryIsolineAvoidanceZoneCategory)
]
