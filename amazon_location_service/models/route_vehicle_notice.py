from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_route_vehicle_notice import CodeRouteVehicleNoticeOrStr
from .enums.impact import ImpactOrStr
from .route_vehicle_notice_detail import RouteVehicleNoticeDetail, RouteVehicleNoticeDetailDict


class RouteVehicleNotice(SdkBaseModel):
    code: CodeRouteVehicleNoticeOrStr = Field(alias="Code")
    """Code corresponding to the issue."""

    details: list[RouteVehicleNoticeDetail] = Field(alias="Details")
    """Additional details of the notice."""

    impact: Optional[ImpactOrStr] = Field(default=UNSET, alias="Impact")
    """Impact corresponding to the issue. While Low impact notices can be safely ignored, High impact notices must be
    evaluated further to determine the impact."""


class RouteVehicleNoticeDict(TypedDict):
    code: CodeRouteVehicleNoticeOrStr
    details: list[RouteVehicleNoticeDetailDict]
    impact: NotRequired[ImpactOrStr]
