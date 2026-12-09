from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.category_isoline_avoidance_zone_category import CategoryIsolineAvoidanceZoneCategoryOrStr


class IsolineAvoidanceZoneCategory(SdkBaseModel):
    category: Optional[CategoryIsolineAvoidanceZoneCategoryOrStr] = Field(default=UNSET, alias="Category")
    """The type of regulated zone: CongestionPricing for toll zones based on traffic levels, Environmental for
    low-emission zones, or Vignette for areas requiring special permits or stickers."""


class IsolineAvoidanceZoneCategoryDict(TypedDict):
    category: NotRequired[CategoryIsolineAvoidanceZoneCategoryOrStr]
