from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Circle(SdkBaseModel):
    center: list[float] = Field(alias="Center")
    """A single point geometry, specifying the center of the circle, using WGS 84 coordinates, in the form [longitude,
    latitude]."""

    radius: float = Field(alias="Radius")
    """The radius of the circle in meters. Must be greater than zero and no larger than 100,000 (100 kilometers)."""


class CircleDict(TypedDict):
    center: list[float]
    radius: float
