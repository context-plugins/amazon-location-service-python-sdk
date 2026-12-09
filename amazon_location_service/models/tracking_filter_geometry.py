from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TrackingFilterGeometry(SdkBaseModel):
    polygon: Optional[list[list[list[float]]]] = Field(default=UNSET, alias="Polygon")
    """The set of arrays which define the polygon. A polygon can have between 4 and 1000 vertices."""


class TrackingFilterGeometryDict(TypedDict):
    polygon: NotRequired[list[list[list[float]]]]
