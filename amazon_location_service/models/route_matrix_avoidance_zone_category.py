from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.category_route_matrix_avoidance_zone_category import CategoryRouteMatrixAvoidanceZoneCategoryOrStr


class RouteMatrixAvoidanceZoneCategory(SdkBaseModel):
    category: Optional[CategoryRouteMatrixAvoidanceZoneCategoryOrStr] = Field(default=UNSET, alias="Category")
    """Zone category to be avoided."""


class RouteMatrixAvoidanceZoneCategoryDict(TypedDict):
    category: NotRequired[CategoryRouteMatrixAvoidanceZoneCategoryOrStr]
