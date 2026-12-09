from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_amazon_location_service_routes_api import CodeAmazonLocationServiceRoutesApiOrStr
from .enums.impact import ImpactOrStr


class RouteResponseNotice(SdkBaseModel):
    code: CodeAmazonLocationServiceRoutesApiOrStr = Field(alias="Code")
    """Code corresponding to the issue."""

    impact: Optional[ImpactOrStr] = Field(default=UNSET, alias="Impact")
    """Impact corresponding to the issue. While Low impact notices can be safely ignored, High impact notices must be
    evaluated further to determine the impact."""


class RouteResponseNoticeDict(TypedDict):
    code: CodeAmazonLocationServiceRoutesApiOrStr
    impact: NotRequired[ImpactOrStr]
