from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.steering_direction import SteeringDirectionOrStr
from .localized_string import LocalizedString, LocalizedStringDict


class RouteRoundaboutExitStepDetails(SdkBaseModel):
    intersection: list[LocalizedString] = Field(alias="Intersection")
    """Name of the intersection, if applicable to the step."""

    relative_exit: Optional[int] = Field(default=UNSET, alias="RelativeExit")
    """Exit to be taken."""

    roundabout_angle: Optional[float] = Field(default=UNSET, alias="RoundaboutAngle")
    """Angle of the roundabout."""

    steering_direction: Optional[SteeringDirectionOrStr] = Field(default=UNSET, alias="SteeringDirection")
    """Steering direction for the step."""


class RouteRoundaboutExitStepDetailsDict(TypedDict):
    intersection: list[LocalizedStringDict]
    relative_exit: NotRequired[int]
    roundabout_angle: NotRequired[float]
    steering_direction: NotRequired[SteeringDirectionOrStr]
