from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Step(SdkBaseModel):
    start_position: list[float] = Field(alias="StartPosition")
    """The starting position of a step. If the position is the first step in the leg, this position is the same as the
    start position of the leg."""

    end_position: list[float] = Field(alias="EndPosition")
    """The end position of a step. If the position the last step in the leg, this position is the same as the end
    position of the leg."""

    distance: float = Field(alias="Distance")
    """The travel distance between the step's StartPosition and EndPosition."""

    duration_seconds: float = Field(alias="DurationSeconds")
    """The estimated travel time, in seconds, from the step's StartPosition to the EndPosition. . The travel mode and
    departure time that you specify in the request determines the calculated time."""

    geometry_offset: Optional[int] = Field(default=UNSET, alias="GeometryOffset")
    """Represents the start position, or index, in a sequence of steps within the leg's line string geometry. For
    example, the index of the first step in a leg geometry is 0. Included in the response for queries that set
    IncludeLegGeometry to True."""


class StepDict(TypedDict):
    start_position: list[float]
    end_position: list[float]
    distance: float
    duration_seconds: float
    geometry_offset: NotRequired[int]
