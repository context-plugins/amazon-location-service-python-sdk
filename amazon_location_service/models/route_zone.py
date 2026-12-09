from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.category_amazon_location_service_routes_api import CategoryAmazonLocationServiceRoutesApiOrStr


class RouteZone(SdkBaseModel):
    category: Optional[CategoryAmazonLocationServiceRoutesApiOrStr] = Field(default=UNSET, alias="Category")
    """The zone category."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the zone."""


class RouteZoneDict(TypedDict):
    category: NotRequired[CategoryAmazonLocationServiceRoutesApiOrStr]
    name: NotRequired[str]
