from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RouteMatrixAutoCircle(SdkBaseModel):
    margin: Optional[int] = Field(default=UNSET, alias="Margin")
    """The minimal distance, in meters, between any waypoint and the perimeter of the circle auto-defined for the
    boundary. Some margin is usually recommended so that the routing has enough leeway to travel from one waypoint to
    another optimally without conflicting with the routing boundary. The total of MaxRadius and Margin must be less than
    or equal to 200,000 meters."""

    max_radius: Optional[int] = Field(default=UNSET, alias="MaxRadius")
    """The maximum radius, in meters, that the auto-defined Circle boundary should have, before the Margin distance is
    added to the circle. The total of MaxRadius and Margin must be less than or equal to 200,000 meters."""


class RouteMatrixAutoCircleDict(TypedDict):
    margin: NotRequired[int]
    max_radius: NotRequired[int]
