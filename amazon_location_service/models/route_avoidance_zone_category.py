from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.category_route_avoidance_zone_category import CategoryRouteAvoidanceZoneCategoryOrStr


class RouteAvoidanceZoneCategory(SdkBaseModel):
    category: CategoryRouteAvoidanceZoneCategoryOrStr = Field(alias="Category")
    """Zone category to be avoided."""


class RouteAvoidanceZoneCategoryDict(TypedDict):
    category: CategoryRouteAvoidanceZoneCategoryOrStr
