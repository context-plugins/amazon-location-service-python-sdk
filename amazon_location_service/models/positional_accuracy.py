from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PositionalAccuracy(SdkBaseModel):
    horizontal: float = Field(alias="Horizontal")
    """Estimated maximum distance, in meters, between the measured position and the true position of a device, along the
    Earth's surface."""


class PositionalAccuracyDict(TypedDict):
    horizontal: float
