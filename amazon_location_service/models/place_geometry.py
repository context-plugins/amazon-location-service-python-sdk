from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PlaceGeometry(SdkBaseModel):
    point: Optional[list[float]] = Field(default=UNSET, alias="Point")
    """A single point geometry specifies a location for a Place using WGS 84 coordinates: x — Specifies the x coordinate
    or longitude. y — Specifies the y coordinate or latitude."""


class PlaceGeometryDict(TypedDict):
    point: NotRequired[list[float]]
