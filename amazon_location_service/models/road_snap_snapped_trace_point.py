from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RoadSnapSnappedTracePoint(SdkBaseModel):
    confidence: float = Field(alias="Confidence")
    """Confidence value for the correctness of this point match."""

    original_position: list[float] = Field(alias="OriginalPosition")
    """Position of the TracePoint provided within the request, at the same index."""

    snapped_position: list[float] = Field(alias="SnappedPosition")
    """Snapped position of the TracePoint provided within the request, at the same index."""


class RoadSnapSnappedTracePointDict(TypedDict):
    confidence: float
    original_position: list[float]
    snapped_position: list[float]
