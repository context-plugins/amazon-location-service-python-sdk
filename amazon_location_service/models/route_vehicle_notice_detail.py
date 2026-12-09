from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_violated_constraints import RouteViolatedConstraints, RouteViolatedConstraintsDict


class RouteVehicleNoticeDetail(SdkBaseModel):
    title: Optional[str] = Field(default=UNSET, alias="Title")
    """The notice title."""

    violated_constraints: Optional[RouteViolatedConstraints] = Field(default=UNSET, alias="ViolatedConstraints")


class RouteVehicleNoticeDetailDict(TypedDict):
    title: NotRequired[str]
    violated_constraints: NotRequired[RouteViolatedConstraintsDict]
