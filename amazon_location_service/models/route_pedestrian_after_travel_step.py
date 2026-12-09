from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RoutePedestrianAfterTravelStep(SdkBaseModel):
    duration: int = Field(alias="Duration")
    """Duration of the step. Unit: seconds"""

    instruction: Optional[str] = Field(default=UNSET, alias="Instruction")
    """Brief description of the step in the requested language. Only available when the TravelStepType is Default."""

    type_: Literal["Wait"] = Field(default="Wait", alias="Type")
    """Type of the step."""


class RoutePedestrianAfterTravelStepDict(TypedDict):
    duration: int
    instruction: NotRequired[str]
    type_: Literal["Wait"]
