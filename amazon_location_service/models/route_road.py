from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_route_road import TypeRouteRoadOrStr
from .localized_string import LocalizedString, LocalizedStringDict
from .route_number import RouteNumber, RouteNumberDict


class RouteRoad(SdkBaseModel):
    road_name: list[LocalizedString] = Field(alias="RoadName")
    """Name of the road (localized)."""

    route_number: list[RouteNumber] = Field(alias="RouteNumber")
    """Route number of the road."""

    towards: list[LocalizedString] = Field(alias="Towards")
    """Names of destinations that can be reached when traveling on the road."""

    type_: Optional[TypeRouteRoadOrStr] = Field(default=UNSET, alias="Type")
    """The type of road."""


class RouteRoadDict(TypedDict):
    road_name: list[LocalizedStringDict]
    route_number: list[RouteNumberDict]
    towards: list[LocalizedStringDict]
    type_: NotRequired[TypeRouteRoadOrStr]
