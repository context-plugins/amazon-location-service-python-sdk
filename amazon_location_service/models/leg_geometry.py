from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LegGeometry(SdkBaseModel):
    line_string: Optional[list[list[float]]] = Field(default=UNSET, alias="LineString")
    """An ordered list of positions used to plot a route on a map. The first position is closest to the start position
    for the leg, and the last position is the closest to the end position for the leg. For example, [[-123.117,
    49.284],[-123.115, 49.285],[-123.115, 49.285]]"""


class LegGeometryDict(TypedDict):
    line_string: NotRequired[list[list[float]]]
