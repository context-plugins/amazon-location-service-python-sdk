from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribution_type import AttributionTypeOrStr
from .route_web_link import RouteWebLink, RouteWebLinkDict


class RouteAttribution(SdkBaseModel):
    attribution_type: Optional[AttributionTypeOrStr] = Field(default=UNSET, alias="AttributionType")
    """The type of the attribution link."""

    web_link: RouteWebLink = Field(alias="WebLink")


class RouteAttributionDict(TypedDict):
    attribution_type: NotRequired[AttributionTypeOrStr]
    web_link: RouteWebLinkDict
