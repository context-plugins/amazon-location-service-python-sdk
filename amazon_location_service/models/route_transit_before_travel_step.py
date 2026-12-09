from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RouteTransitBeforeTravelStep(SdkBaseModel):
    duration: int = Field(alias="Duration")
    """Duration of the step. Unit: seconds"""

    instruction: Optional[str] = Field(default=UNSET, alias="Instruction")
    """Brief description of the step in the requested language."""

    type_: Literal["Board"] = Field(default="Board", alias="Type")
    """Type of the step."""


class RouteTransitBeforeTravelStepDict(TypedDict):
    duration: int
    instruction: NotRequired[str]
    type_: Literal["Board"]
