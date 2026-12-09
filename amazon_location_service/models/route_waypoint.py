from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_matching_options import RouteMatchingOptions, RouteMatchingOptionsDict
from .route_side_of_street_options import RouteSideOfStreetOptions, RouteSideOfStreetOptionsDict


class RouteWaypoint(SdkBaseModel):
    avoid_actions_for_distance: Optional[int] = Field(default=UNSET, alias="AvoidActionsForDistance")
    """Avoids actions for the provided distance. This is typically to consider for users in moving vehicles who may not
    have sufficient time to make an action at an origin or a destination. Not supported in ap-southeast-1 and
    ap-southeast-5 regions for GrabMaps customers."""

    avoid_u_turns: Optional[bool] = Field(default=UNSET, alias="AvoidUTurns")
    """Avoid U-turns for calculation on highways and motorways. Not supported in ap-southeast-1 and ap-southeast-5
    regions for GrabMaps customers."""

    heading: Optional[float] = Field(default=UNSET, alias="Heading")
    """GPS Heading at the position. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps
    customers."""

    matching: Optional[RouteMatchingOptions] = Field(default=UNSET, alias="Matching")
    pass_through: Optional[bool] = Field(default=UNSET, alias="PassThrough")
    """If the waypoint should not be treated as a stop. If yes, the waypoint is passed through and doesn't split the
    route into different legs. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers."""

    position: list[float] = Field(alias="Position")
    """Position in World Geodetic System (WGS 84) format: [longitude, latitude]."""

    side_of_street: Optional[RouteSideOfStreetOptions] = Field(default=UNSET, alias="SideOfStreet")
    stop_duration: Optional[int] = Field(default=UNSET, alias="StopDuration")
    """Duration of the stop. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. Unit:
    seconds"""


class RouteWaypointDict(TypedDict):
    avoid_actions_for_distance: NotRequired[int]
    avoid_u_turns: NotRequired[bool]
    heading: NotRequired[float]
    matching: NotRequired[RouteMatchingOptionsDict]
    pass_through: NotRequired[bool]
    position: list[float]
    side_of_street: NotRequired[RouteSideOfStreetOptionsDict]
    stop_duration: NotRequired[int]
