from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.steering_direction import SteeringDirectionOrStr
from .enums.turn_intensity import TurnIntensityOrStr
from .localized_string import LocalizedString, LocalizedStringDict


class RouteExitStepDetails(SdkBaseModel):
    intersection: list[LocalizedString] = Field(alias="Intersection")
    """Name of the intersection, if applicable to the step."""

    relative_exit: Optional[int] = Field(default=UNSET, alias="RelativeExit")
    """Exit to be taken."""

    steering_direction: Optional[SteeringDirectionOrStr] = Field(default=UNSET, alias="SteeringDirection")
    """Steering direction for the step."""

    turn_angle: Optional[float] = Field(default=UNSET, alias="TurnAngle")
    """Angle of the turn."""

    turn_intensity: Optional[TurnIntensityOrStr] = Field(default=UNSET, alias="TurnIntensity")
    """Intensity of the turn."""


class RouteExitStepDetailsDict(TypedDict):
    intersection: list[LocalizedStringDict]
    relative_exit: NotRequired[int]
    steering_direction: NotRequired[SteeringDirectionOrStr]
    turn_angle: NotRequired[float]
    turn_intensity: NotRequired[TurnIntensityOrStr]
