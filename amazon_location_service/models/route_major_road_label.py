from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .localized_string import LocalizedString, LocalizedStringDict
from .route_number import RouteNumber, RouteNumberDict


class RouteMajorRoadLabel(SdkBaseModel):
    road_name: Optional[LocalizedString] = Field(default=UNSET, alias="RoadName")
    route_number: Optional[RouteNumber] = Field(default=UNSET, alias="RouteNumber")


class RouteMajorRoadLabelDict(TypedDict):
    road_name: NotRequired[LocalizedStringDict]
    route_number: NotRequired[RouteNumberDict]
