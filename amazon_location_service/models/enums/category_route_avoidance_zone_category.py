from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategoryRouteAvoidanceZoneCategory(str, Enum):
    """Zone category to be avoided."""

    CONGESTION_PRICING = "CongestionPricing"
    ENVIRONMENTAL = "Environmental"
    VIGNETTE = "Vignette"

    __str__ = str.__str__


CategoryRouteAvoidanceZoneCategoryOrStr: TypeAlias = Annotated[
    CategoryRouteAvoidanceZoneCategory | str, open_enum_validator(CategoryRouteAvoidanceZoneCategory)
]
