from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RouteTransitTravelStep(SdkBaseModel):
    distance: Optional[int] = Field(default=UNSET, alias="Distance")
    """Distance of the step. Unit: meters"""

    duration: int = Field(alias="Duration")
    """Duration of the step. Unit: seconds"""

    geometry_offset: Optional[int] = Field(default=UNSET, alias="GeometryOffset")
    """Offset in the leg geometry corresponding to the start of this step."""

    instruction: Optional[str] = Field(default=UNSET, alias="Instruction")
    """Brief description of the step in the requested language."""

    type_: Literal["Depart"] = Field(default="Depart", alias="Type")
    """Type of the step."""


class RouteTransitTravelStepDict(TypedDict):
    distance: NotRequired[int]
    duration: int
    geometry_offset: NotRequired[int]
    instruction: NotRequired[str]
    type_: Literal["Depart"]
