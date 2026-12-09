from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .leg_geometry import LegGeometry, LegGeometryDict
from .step import Step, StepDict


class Leg(SdkBaseModel):
    start_position: list[float] = Field(alias="StartPosition")
    """The starting position of the leg. Follows the format [longitude,latitude]. If the StartPosition isn't located on
    a road, it's snapped to a nearby road."""

    end_position: list[float] = Field(alias="EndPosition")
    """The terminating position of the leg. Follows the format [longitude,latitude]. If the EndPosition isn't located on
    a road, it's snapped to a nearby road."""

    distance: float = Field(alias="Distance")
    """The distance between the leg's StartPosition and EndPosition along a calculated route. The default measurement is
    Kilometers unless the request specifies a DistanceUnit of Miles."""

    duration_seconds: float = Field(alias="DurationSeconds")
    """The estimated travel time between the leg's StartPosition and EndPosition. The travel mode and departure time
    that you specify in the request determines the calculated time."""

    geometry: Optional[LegGeometry] = Field(default=UNSET, alias="Geometry")
    steps: list[Step] = Field(alias="Steps")
    """Contains a list of steps, which represent subsections of a leg. Each step provides instructions for how to move
    to the next step in the leg such as the step's start position, end position, travel distance, travel duration, and
    geometry offset."""


class LegDict(TypedDict):
    start_position: list[float]
    end_position: list[float]
    distance: float
    duration_seconds: float
    geometry: NotRequired[LegGeometryDict]
    steps: list[StepDict]
