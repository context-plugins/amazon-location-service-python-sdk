from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_pass_through_place import RoutePassThroughPlace, RoutePassThroughPlaceDict


class RoutePassThroughWaypoint(SdkBaseModel):
    geometry_offset: Optional[int] = Field(default=UNSET, alias="GeometryOffset")
    """Offset in the leg geometry corresponding to the start of this step."""

    place: RoutePassThroughPlace = Field(alias="Place")


class RoutePassThroughWaypointDict(TypedDict):
    geometry_offset: NotRequired[int]
    place: RoutePassThroughPlaceDict
