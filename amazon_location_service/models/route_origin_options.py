from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_matching_options import RouteMatchingOptions, RouteMatchingOptionsDict
from .route_side_of_street_options import RouteSideOfStreetOptions, RouteSideOfStreetOptionsDict


class RouteOriginOptions(SdkBaseModel):
    avoid_actions_for_distance: Optional[int] = Field(default=UNSET, alias="AvoidActionsForDistance")
    """Avoids actions for the provided distance. This is typically to consider for users in moving vehicles who may not
    have sufficient time to make an action at an origin or a destination."""

    avoid_u_turns: Optional[bool] = Field(default=UNSET, alias="AvoidUTurns")
    """Avoid U-turns for calculation on highways and motorways."""

    heading: Optional[float] = Field(default=UNSET, alias="Heading")
    """GPS Heading at the position."""

    matching: Optional[RouteMatchingOptions] = Field(default=UNSET, alias="Matching")
    side_of_street: Optional[RouteSideOfStreetOptions] = Field(default=UNSET, alias="SideOfStreet")


class RouteOriginOptionsDict(TypedDict):
    avoid_actions_for_distance: NotRequired[int]
    avoid_u_turns: NotRequired[bool]
    heading: NotRequired[float]
    matching: NotRequired[RouteMatchingOptionsDict]
    side_of_street: NotRequired[RouteSideOfStreetOptionsDict]
