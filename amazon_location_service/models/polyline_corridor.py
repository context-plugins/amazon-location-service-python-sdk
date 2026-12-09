from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PolylineCorridor(SdkBaseModel):
    polyline: str = Field(alias="Polyline")
    """An ordered list of positions used to plot a route on a map in a lossy compression format. LineString and Polyline
    are mutually exclusive properties."""

    radius: int = Field(alias="Radius")
    """Considers all roads within the provided radius to match the provided destination to. The roads that are
    considered are determined by the provided Strategy. Unit: meters"""


class PolylineCorridorDict(TypedDict):
    polyline: str
    radius: int
