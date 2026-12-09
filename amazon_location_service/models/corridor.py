from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Corridor(SdkBaseModel):
    line_string: list[list[float]] = Field(alias="LineString")
    """An ordered list of positions used to plot a route on a map. LineString and Polyline are mutually exclusive
    properties."""

    radius: int = Field(alias="Radius")
    """Radius that defines the width of the corridor."""


class CorridorDict(TypedDict):
    line_string: list[list[float]]
    radius: int
