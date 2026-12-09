from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IsolineThresholds(SdkBaseModel):
    distance: Optional[list[int]] = Field(default=UNSET, alias="Distance")
    """List of travel distances in meters. For example, [1000, 2000, 5000] would calculate areas reachable within 1, 2,
    and 5 kilometers."""

    time: Optional[list[int]] = Field(default=UNSET, alias="Time")
    """List of travel times in seconds. For example, [300, 600, 900] would calculate areas reachable within 5, 10, and
    15 minutes."""


class IsolineThresholdsDict(TypedDict):
    distance: NotRequired[list[int]]
    time: NotRequired[list[int]]
