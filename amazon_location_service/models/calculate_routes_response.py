from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.leg_geometry_format import LegGeometryFormatOrStr
from .route import Route, RouteDict
from .route_response_notice import RouteResponseNotice, RouteResponseNoticeDict


class CalculateRoutesResponse(SdkBaseModel):
    leg_geometry_format: LegGeometryFormatOrStr = Field(alias="LegGeometryFormat")
    """Specifies the format of the geometry returned for each leg of the route."""

    notices: list[RouteResponseNotice] = Field(alias="Notices")
    """Notices are additional information returned that indicate issues that occurred during route calculation. Not
    supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers."""

    pricing_bucket: str = Field(alias="PricingBucket")
    """The pricing bucket for which the query is charged at."""

    routes: list[Route] = Field(alias="Routes")
    """The path from the origin to the destination."""


class CalculateRoutesResponseDict(TypedDict):
    leg_geometry_format: LegGeometryFormatOrStr
    notices: list[RouteResponseNoticeDict]
    pricing_bucket: str
    routes: list[RouteDict]
