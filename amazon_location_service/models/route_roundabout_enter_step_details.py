from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.steering_direction import SteeringDirectionOrStr
from .enums.turn_intensity import TurnIntensityOrStr
from .localized_string import LocalizedString, LocalizedStringDict


class RouteRoundaboutEnterStepDetails(SdkBaseModel):
    intersection: list[LocalizedString] = Field(alias="Intersection")
    """Name of the intersection, if applicable to the step."""

    steering_direction: Optional[SteeringDirectionOrStr] = Field(default=UNSET, alias="SteeringDirection")
    """Steering direction for the step."""

    turn_angle: Optional[float] = Field(default=UNSET, alias="TurnAngle")
    """Angle of the turn."""

    turn_intensity: Optional[TurnIntensityOrStr] = Field(default=UNSET, alias="TurnIntensity")
    """Intensity of the turn."""


class RouteRoundaboutEnterStepDetailsDict(TypedDict):
    intersection: list[LocalizedStringDict]
    steering_direction: NotRequired[SteeringDirectionOrStr]
    turn_angle: NotRequired[float]
    turn_intensity: NotRequired[TurnIntensityOrStr]
